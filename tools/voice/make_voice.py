"""Creates the clips in voice/.

    python make_voice.py               every phrase that has no clip yet
    python make_voice.py num_7 reward  these phrases again

Each phrase is spoken by Chatterbox Multilingual V3 in the voice of reference.wav. A take is kept only if a
Hebrew phoneme recognizer hears exactly what phrases.py asks for, stress included. The most natural one wins.
"""
import json
import logging
import re
import sys
from pathlib import Path

import librosa
import numpy as np
import soundfile as sf
import torch
from transformers import AutoModelForSpeechSeq2Seq, AutoProcessor

import chatterbox.models.tokenizers.tokenizer as tokenizer
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from phrases import CLIPS

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / 'voice'
GOOD_TAKES, MAX_TAKES = 3, 25
DEVICE = 'cuda' if torch.cuda.device_count() else 'cpu'
DTYPE = torch.float16 if DEVICE == 'cuda' else torch.float32
LEAD_IN = 'טוֹב. '  # spoken first and cut off, because the start of a very short text comes out clipped
ASCII_TO_IPA = {'dZ': 'dʒ', 'tS': 'tʃ', 'S': 'ʃ', 'Z': 'ʒ', 'q': 'ʔ', "'": 'ˈ', 'r': 'ʁ', 'x': 'χ', 'g': 'ɡ'}
VOWELS = 'aeiou'


def segments(x, sr):
    """Spoken stretches as (start, end) in seconds."""
    hop, win = int(sr * 0.01), int(sr * 0.025)
    rms = np.array([np.sqrt(np.mean(x[i:i + win] ** 2) + 1e-12) for i in range(0, max(1, len(x) - win), hop)])
    loud, found = 20 * np.log10(rms / np.percentile(rms, 95)) > -38, []
    for i in np.flatnonzero(loud):
        if found and i - found[-1][1] <= 6:
            found[-1][1] = i + 1
        else:
            found.append([i, i + 1])
    return [(a * 0.01, b * 0.01 + 0.015) for a, b in found if b - a >= 4]


def cut(x, sr):
    """Removes the lead-in and the silence around the phrase. None if there is no clear pause after the lead-in."""
    parts = segments(x, sr)
    for k in range(len(parts) - 1):
        spoken, pause = parts[k][1] - parts[0][0], parts[k + 1][0] - parts[k][1]
        if spoken > 0.9:
            return None
        if pause >= 0.13 and spoken >= 0.12:
            start, end = parts[k + 1][0] - 0.03, min(len(x) / sr, parts[-1][1] + 0.1)
            y = x[int(start * sr):int(end * sr)].copy()
            fade_in, fade_out = int(0.008 * sr), int(0.05 * sr)
            y[:fade_in] *= np.linspace(0, 1, fade_in)
            y[-fade_out:] *= np.linspace(1, 0, fade_out)
            return y
    return None


def sounds(text):
    """The sounds of a text, with stressed vowels in capitals.

    Drops the differences that are not mistakes in everyday Hebrew, such as ej/e and a silent ʔ or h.
    """
    text = re.sub('ˈ(.)', lambda m: m[1].upper(), text)
    text = re.sub('[^a-zAEIOUʃʒχʁɡ]', '', text.replace('h', '')).replace('w', 'v')
    return re.sub('([eE])j', r'\1', re.sub('([iI])j|j([iI])', r'\1\2', text))


def is_exact(heard, wanted):
    """Compares sounds and not words, because the recognizer sometimes splits words elsewhere."""
    heard = sounds(heard)
    for option in wanted.split('|'):
        if heard.lower() != sounds(option).lower():
            continue
        start, stress_is_right = 0, True
        for word in map(sounds, option.split()):
            said = heard[start:start + len(word)]
            start += len(word)
            if sum(c in VOWELS for c in word.lower()) > 1 and word != word.lower() and said != said.lower():
                stress_is_right &= [c.isupper() for c in said] == [c.isupper() for c in word]
        if stress_is_right:
            return True
    return False


def even_loudness(x, sr):
    hop = int(sr * 0.02)
    level = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2) + 1e-12) for i in range(0, len(x) - hop, hop)])
    y = x * 10 ** (-19 / 20) / np.sqrt(np.mean(level[level > np.percentile(level, 95) * 0.12] ** 2))
    return y * min(1, 0.87 / np.max(np.abs(y)))


def main():
    logging.disable(logging.WARNING)
    names = sys.argv[1:] or [n for n in CLIPS if not (OUT / f'{n}.mp3').exists()]
    tokenizer.add_hebrew_diacritics = lambda text: text  # phrases.py already has niqqud
    voice = ChatterboxMultilingualTTS.from_pretrained(device=DEVICE, t3_model='v3')
    voice.prepare_conditionals(str(HERE / 'reference.wav'), exaggeration=0.55)
    processor = AutoProcessor.from_pretrained('renikud/whisper-he-ipa')
    ear = AutoModelForSpeechSeq2Seq.from_pretrained('renikud/whisper-he-ipa', dtype=DTYPE).to(DEVICE).eval()
    judge = torch.hub.load('tarepan/SpeechMOS:v1.2.0', 'utmos22_strong', trust_repo=True).to(DEVICE).eval()

    @torch.inference_mode()
    def listen(x16):
        features = processor(np.pad(x16, 3200), sampling_rate=16000, return_tensors='pt').input_features
        ids = ear.generate(features.to(DEVICE, DTYPE), language='he', task='transcribe', max_new_tokens=120)
        heard = processor.batch_decode(ids, skip_special_tokens=True)[0]
        for a, b in ASCII_TO_IPA.items():
            heard = heard.replace(a, b)
        return heard, float(judge(torch.from_numpy(x16).unsqueeze(0).to(DEVICE), 16000))

    failed = []
    for name in names:
        text, wanted = CLIPS[name]
        good = []
        for take in range(MAX_TAKES):
            torch.manual_seed(take * 1000 + sum(map(ord, name)))
            x = voice.generate(LEAD_IN + text, language_id='he', cfg_weight=0.45, exaggeration=0.55, temperature=0.65)
            y = cut(x.squeeze(0).numpy(), voice.sr)
            if y is None:
                continue
            heard, natural = listen(librosa.resample(y, orig_sr=voice.sr, target_sr=16000))
            if is_exact(re.sub('[^a-zʃʒχʁɡʔˈ ]', ' ', heard), wanted):
                good.append((natural, y))
            if len(good) == GOOD_TAKES:
                break
        if not good:
            failed.append(name)
            print(f'{name}: no exact take, check the niqqud', flush=True)
            continue
        natural, y = max(good, key=lambda g: g[0])
        sf.write(OUT / f'{name}.mp3', even_loudness(y, voice.sr), voice.sr, format='MP3',
                 subtype='MPEG_LAYER_III', compression_level=0.6, bitrate_mode='CONSTANT')
        print(f'{name}: {len(y) / voice.sr:.1f}s, naturalness {natural:.1f}, {take + 1} takes', flush=True)

    clips = [n for n in CLIPS if (OUT / f'{n}.mp3').exists()]
    (OUT / 'index.json').write_text(json.dumps(clips), encoding='utf-8')
    print(f'{len(clips)} of {len(CLIPS)} clips in {OUT}')
    if failed:
        sys.exit(f'Missing: {", ".join(failed)}')


if __name__ == '__main__':
    main()