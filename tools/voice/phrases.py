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
# How many strawberries (masculine) and cookies (feminine) to put in the basket
STRAWBERRIES = {
 1: ('תּוּת אֶחָד', 'tut ʔeχˈad'), 2: ('שְׁנֵי תּוּתִים', 'ʃnej tutˈim'), 3: ('שְׁלוֹשָׁה תּוּתִים', 'ʃloʃˈa tutˈim'), 4: ('אַרְבָּעָה תּוּתִים', 'ʔaʁbaʔˈa tutˈim'),
 5: ('חֲמִישָּׁה תּוּתִים', 'χamiʃˈa tutˈim'), 6: ('שִׁישָּׁה תּוּתִים', 'ʃiʃˈa tutˈim'), 7: ('שִׁבְעָה תּוּתִים', 'ʃivʔˈa tutˈim'), 8: ('שְׁמוֹנָה תּוּתִים', 'ʃmonˈa tutˈim'),
}
COOKIES = {1: ('עוּגִיָּה אַחַת', 'ʔuɡijˈa ʔaχˈat'), 2: ('שְׁתֵּי עוּגִיּוֹת', 'ʃtej ʔuɡijˈot')}
for n in range(3, 9): COOKIES[n] = (f'{NUM[n][0]} עוּגִיּוֹת', f'{NUM[n][1]} ʔuɡijˈot')
COOKIES[7] = ('שֵׁבַע עוּגִיּוֹת', 'ʃˈeva ʔuɡijˈot')  # spelled so that the stress falls on "she"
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
 'too_few': ('עוֹד לֹא מַסְפִּיק. תּוֹסִיפִי עוֹד!', 'ʔod lo maspˈik tosˈifi ʔod'),
 'too_many': ('אוֹפְּס, יֵשׁ יוֹתֵר מִדַּי! בּוֹאִי נוֹצִיא קְצָת.', 'ʔops jeʃ jotˈeʁ midˈaj bˈoʔi notsˈi ktsat|ʔups jeʃ jotˈeʁ midˈaj bˈoʔi notsˈi ktsat'),
 'press_green': ('מוּכָנָה? לַחְצִי עַל הַכַּפְתּוֹר הַיָּרוֹק!', 'muχanˈa laχatsˈi ʔal hakaftˈoʁ hajaʁˈok|muχanˈa laχtsˈi ʔal hakaftˈoʁ hajaʁˈok'),
 'more_ask': ('אֵמָה, אֵיפֹה יֵשׁ יוֹתֵר?', 'ʔˈema ʔejfo jeʃ jotˈeʁ'),
 'less_ask': ('אֵמָה, אֵיפֹה יֵשׁ פָּחוֹת?', 'ʔˈema ʔejfo jeʃ paχˈot'),
 'more_again': ('אָז אֵיפֹה יֵשׁ יוֹתֵר?', 'ʔaz ʔejfo jeʃ jotˈeʁ'),
 'less_again': ('אָז אֵיפֹה יֵשׁ פָּחוֹת?', 'ʔaz ʔejfo jeʃ paχˈot'),
 'more_yes': ('נָכוֹן! כָּאן יֵשׁ יוֹתֵר!', 'naχˈon kan jeʃ jotˈeʁ'),
 'less_yes': ('נָכוֹן! כָּאן יֵשׁ פָּחוֹת!', 'naχˈon kan jeʃ paχˈot'),
 'more_here': ('הִנֵּה, כָּאן יֵשׁ יוֹתֵר! לַחְצִי כָּאן.', 'hine kan jeʃ jotˈeʁ laχatsˈi kan|hine kan jeʃ jotˈeʁ laχtsˈi kan'),
 'less_here': ('הִנֵּה, כָּאן יֵשׁ פָּחוֹת! לַחְצִי כָּאן.', 'hine kan jeʃ paχˈot laχatsˈi kan|hine kan jeʃ paχˈot laχtsˈi kan'),
 'new_number': ('אֵמָה, יֵשׁ מִסְפָּר חָדָשׁ!', 'ʔˈema jeʃ mispˈaʁ χadˈaʃ'),
 'album_open': ('אֵמָה, תִּרְאִי אֵיזֶה מַדְבֵּקוֹת יָפוֹת!', 'ʔˈema tiʁʔˈi ʔˈejze madbekˈot jafˈot'),
 'album_empty': ('עוֹד אֵין מַדְבֵּקוֹת. בּוֹאִי נְשַׂחֵק!', 'ʔod ʔejn madbekˈot bˈoʔi nesaχˈek'),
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
for n in range(1, 9):
    CLIPS[f'give_a_{n}'] = (f'אֵמָה, שִׂימִי {STRAWBERRIES[n][0]} בַּסַּל!', f'ʔˈema sˈimi {STRAWBERRIES[n][1]} basˈal')
    CLIPS[f'give_b_{n}'] = (f'אֵמָה, שִׂימִי {COOKIES[n][0]} בַּסַּל!', f'ʔˈema sˈimi {COOKIES[n][1]} basˈal')
for kind, amounts in (('a', STRAWBERRIES), ('b', COOKIES)):  # "one" comes out clearer at the end
    CLIPS[f'give_{kind}_1'] = (f'אֵמָה, שִׂימִי בַּסַּל {amounts[1][0]}!', f'ʔˈema sˈimi basˈal {amounts[1][1]}')
for n in (9, 19):  # "safart tesha" runs together and sounds like "safarta", so these two skip the verb
    CLIPS[f'counted_{n}'] = (f'יָפֶה! {NUM[n][0]}! אֵיפֹה הַמִּסְפָּר {NUM[n][0]}?', f'jafˈe {NUM[n][1]} ʔejfo hamispˈaʁ {NUM[n][1]}')
