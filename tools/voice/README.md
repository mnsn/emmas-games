# The game's voice

`voice/` has one clip for every phrase in the game. The clips were made with
[Chatterbox Multilingual V3](https://github.com/resemble-ai/chatterbox) (MIT), in a voice designed with
[VoxCPM2](https://huggingface.co/openbmb/VoxCPM2) (Apache 2.0). `reference.wav` is that voice. It is not a real person.

## Adding or changing a phrase

1. Edit `phrases.py`: the text with niqqud, and how it should sound.
2. Run `python make_voice.py <clip name>`. Without a name it makes every clip that is missing.
3. In `sw.js`, raise the number in `CACHE`, so tablets save the new clips for offline use.

A take is kept only if [whisper-he-ipa](https://huggingface.co/renikud/whisper-he-ipa) hears exactly the sounds and
stress in `phrases.py`. That catches mistakes such as "sheva esre" instead of "shva esre" for 17.

This needs Chatterbox installed from its repository, because V3 is not in the pip release yet. With an NVIDIA GPU
(about 6 GB of free memory and a CUDA build of PyTorch) a take needs about 2 seconds. Without one it runs on the CPU,
at about 10 seconds.
