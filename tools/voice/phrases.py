"""Everything the game says: clip name -> (text with niqqud, how it should sound).

The sound is Hebrew IPA, with ˈ before the stressed vowel. Leave ˈ out where either stress is fine,
and separate accepted variants with |. Keep the names in sync with Phrases in index.html.
"""
NUM = {
 1: ('אַחַת', 'ʔaχˈat'), 2: ('שְׁתַּיִם', 'ʃtˈajim'), 3: ('שָׁלוֹשׁ', 'ʃalˈoʃ'), 4: ('אַרְבַּע', 'ʔaʁba'), 5: ('חָמֵשׁ', 'χamˈeʃ'),
 6: ('שֵׁשׁ', 'ʃˈeʃ'), 7: ('שֶׁבַע', 'ʃˈeva'), 8: ('שְׁמוֹנֶה', 'ʃmone'), 9: ('תֵּשַׁע', 'tˈeʃa'), 10: ('עֶשֶׂר', 'ʔˈeseʁ'),
 11: ('אַחַת עֶשְׂרֵה', 'ʔaχˈat ʔesʁˈe'), 12: ('שְׁתֵּים עֶשְׂרֵה', 'ʃtˈem ʔesʁˈe'), 13: ('שְׁלוֹשׁ עֶשְׂרֵה', 'ʃlˈoʃ ʔesʁˈe'), 14: ('אַרְבַּע עֶשְׂרֵה', 'ʔaʁba ʔesʁˈe'), 15: ('חֲמֵשׁ עֶשְׂרֵה', 'χamˈeʃ ʔesʁˈe'),
 16: ('שֵׁשׁ עֶשְׂרֵה', 'ʃˈeʃ ʔesʁˈe'), 17: ('שְׁבַע עֶשְׂרֵה', 'ʃvˈa ʔesʁˈe'), 18: ('שְׁמוֹנֶה עֶשְׂרֵה', 'ʃmone ʔesʁˈe'), 19: ('תְּשַׁע עֶשְׂרֵה', 'tʃˈa ʔesʁˈe'), 20: ('עֶשְׂרִים', 'ʔesʁˈim'),
}
HINTS = {
 1: ('אַחַת נִרְאֵית כְּמוֹ מַקֵּל יָשָׁר.', 'ʔaχˈat niʁʔˈet kmo makˈel jaʃˈaʁ'),
 2: ('שְׁתַּיִם נִרְאֵית כְּמוֹ בַּרְבּוּר.', 'ʃtˈajim niʁʔˈet kmo baʁbˈuʁ'),
 3: ('לְשָׁלוֹשׁ יֵשׁ שְׁתֵּי בְּטָנִים עֲגוּלוֹת.', 'leʃalˈoʃ jeʃ ʃtej btanˈim ʔaɡulˈot|leʃalˈoʃ jeʃ ʃtej betanˈim ʔaɡulˈot'),
 4: ('אַרְבַּע נִרְאֵית כְּמוֹ כִּיסֵּא הָפוּךְ.', 'ʔaʁba niʁʔˈet kmo kisˈe hafˈuχ'),
 5: ('לְחָמֵשׁ יֵשׁ כּוֹבַע וְבֶּטֶן עֲגוּלָּה.', 'leχamˈeʃ jeʃ kˈova vebˈeten ʔaɡulˈa'),
 6: ('לְשֵׁשׁ יֵשׁ בֶּטֶן עֲגוּלָּה לְמַטָּה.', 'leʃˈeʃ jeʃ bˈeten ʔaɡulˈa lemˈata'),
 7: ('שֶׁבַע נִרְאֵית כְּמוֹ דֶּגֶל.', 'ʃˈeva niʁʔˈet kmo dˈeɡel'),
 8: ('שְׁמוֹנֶה נִרְאֵית כְּמוֹ אִישׁ שֶׁלֶג, שְׁנֵי עִיגּוּלִים.', 'ʃmone niʁʔˈet kmo ʔiʃ ʃˈeleɡ ʃnej ʔiɡulˈim'),
 9: ('לְתֵּשַׁע יֵשׁ רֹאשׁ עָגוֹל לְמַעְלָה.', 'letˈeʃa jeʃ ʁoʃ ʔaɡˈol lemˈala'),
 10: ('עֶשֶׂר זֶה אַחַת וְאֶפֶס בְּיַחַד.', 'ʔˈeseʁ ze ʔaχˈat veʔˈefes bejˈaχad'),
 20: ('עֶשְׂרִים זֶה עֶשֶׂר וְעוֹד עֶשֶׂר.', 'ʔesʁˈim ze ʔˈeseʁ veʔod ʔˈeseʁ'),
}
for n in range(11, 20): HINTS[n] = (f'{NUM[n][0]} זֶה עֶשֶׂר וְעוֹד {NUM[n-10][0]}.', f'{NUM[n][1]} ze ʔˈeseʁ veʔod {NUM[n-10][1]}')
CLIPS = {
 'count_a': ('אֵמָה, כַּמָּה יֵשׁ כָּאן?', 'ʔˈema kˈama jeʃ kan'),
 'count_b': ('בּוֹאִי נִסְפּוֹר בְּיַחַד! כַּמָּה יֵשׁ כָּאן?', 'bˈoʔi nispˈoʁ bejˈaχad kˈama jeʃ kan'),
 'well_counted_a': ('יָפֶה סָפַרְתּ, אֵמָה!', 'jafˈe safˈaʁt ʔˈema'),
 'well_counted_b': ('אֵיזֶה יוֹפִי שֶׁל סְפִירָה!', 'ʔˈejze jˈofi ʃel sfiʁˈa'),
 'well_done_a': ('כּוֹל הַכָּבוֹד, אֵמָה!', 'kol hakavˈod ʔˈema'),
 'well_done_b': ('יוֹפִי, אֵמָה! מָצָאת!', 'jˈofi ʔˈema matsˈat'),
 'well_done_c': ('אֵיזֶה יוֹפִי, הִצְלַחַתּ!', 'ʔˈejze jˈofi hitslˈaχat'),
 'tap_it': ('לַחֲצִי עָלָיו!', 'laχatsˈi ʔalˈav|laχtsˈi ʔalˈav'),
 'count_together': ('לֹא נוֹרָא, בּוֹאִי נִסְפּוֹר בְּיַחַד!', 'lo noʁˈa bˈoʔi nispˈoʁ bejˈaχad'),
 'so_how_many': ('אָז כַּמָּה יֵשׁ?', 'ʔaz kˈama jeʃ'),
 'reward': ('וָואוּ, אֵמָה! חֲמִישָּׁה כּוֹכָבִים! הִנֵּה מַדְבֵּקָה חֲדָשָׁה!', 'vaʔu ʔˈema χamiʃˈa koχavˈim hine madbekˈa χadaʃˈa'),
 'learn_intro': ('אֵמָה, לַחֲצִי עַל אֵיזֶה מִסְפָּר שֶׁאַתּ רוֹצָה, וְנַכִּיר אוֹתוֹ בְּיַחַד!', 'ʔˈema laχatsˈi ʔal ʔˈejze mispˈaʁ ʃeʔat ʁotsˈa venakˈiʁ ʔotˈo bejˈaχad|ʔˈema laχtsˈi ʔal ʔˈejze mispˈaʁ ʃeʔat ʁotsˈa venakˈiʁ ʔotˈo bejˈaχad'),
}
for n, (w, i) in NUM.items():
    CLIPS[f'num_{n}'] = (f'{w}.', i)
    CLIPS[f'find_a_{n}'] = (f'אֵמָה, אֵיפֹה הַמִּסְפָּר {w}?', f'ʔˈema ʔejfo hamispˈaʁ {i}')
    CLIPS[f'find_b_{n}'] = (f'בּוֹאִי נִמְצָא אֶת הַמִּסְפָּר {w}!', f'bˈoʔi nimtsˈa ʔet hamispˈaʁ {i}')
    CLIPS[f'yes_{n}'] = (f'נָכוֹן! זֶה {w}!', f'naχˈon ze {i}')
    CLIPS[f'this_{n}'] = (f'זֶה {w}.', f'ze {i}')
    CLIPS[f'look_{n}'] = (f'בּוֹאִי נְחַפֵּשׂ אֶת {w}.', f'bˈoʔi neχapˈes ʔet {i}')
    CLIPS[f'here_{n}'] = (f'הִנֵּה הַמִּסְפָּר {w}!', f'hine hamispˈaʁ {i}')
    CLIPS[f'counted_{n}'] = (f'יָפֶה! סָפַרְתּ {w}. אֵיפֹה הַמִּסְפָּר {w}?', f'jafˈe safˈaʁt {i} ʔejfo hamispˈaʁ {i}')
    CLIPS[f'hint_{n}'] = HINTS[n]
for n in (9, 19):  # "safart tesha" runs together and sounds like "safarta", so these two skip the verb
    CLIPS[f'counted_{n}'] = (f'יָפֶה! {NUM[n][0]}! אֵיפֹה הַמִּסְפָּר {NUM[n][0]}?', f'jafˈe {NUM[n][1]} ʔejfo hamispˈaʁ {NUM[n][1]}')
