import re
UD_LABEL = {
    ('up', 'Nephi'): 'Up to Nephi', ('down out of', 'Nephi'): 'Down out of Nephi', ('down into', 'Nephi'): 'Down into Nephi from the hill',
    ('down', 'Zarahemla'): 'Down to Zarahemla', ('up out of', 'Zarahemla'): 'Up out of Zarahemla',
    ('down', 'Desolation'): 'Down to Desolation', ('up out of', 'Desolation'): 'Up out of Desolation',
    ('down', 'Jershon'): 'Down into Jershon', ('up/down', 'Middoni'): 'Down to and up out of Middoni',
    ('up', 'Shilom'): 'Up to Shilom', ('up', 'south wilderness'): 'Up into the south wilderness',
    ('down', 'the seashore'): 'Down to the seashore', ('up', 'Moron'): 'Up to Moron', ('down', 'valley of Nimrod'): 'Down into the valley of Nimrod',
    ('up', 'Jerusalem (Old World)'): 'Up to Jerusalem (Old World)', ('down', 'from Jerusalem (Old World)'): 'Down from Jerusalem (Old World)',
}


def build_tests(ctx):
    nodes = ctx['nodes']
    L = lambda ids: ' > '.join(nodes[i]['label'] for i in ids)
    ns_chain, ew_chain = ctx['ns_chain'], ctx['ew_chain']
    T = []

    # ------------------------------------------------------------ DIRECTION
    T.append(dict(
        id='D1', group='Direction', verdict='consistent',
        title='North/South and East/West Links Form No Loop',
        summary=f"The book\u2019s directions never loop back on themselves: {ctx['nns']} north-south and {ctx['new']} east-west links all fit together."  ,
        detail=['Directions are the skeleton of the geography. Lots of separate verses say one place is north, south, east, or west of another, and if they disagreed, no map could work.',
            'String them together and you might loop around until a place ends up north of itself. That never happens, and the links fit on one map. That doesn’t prove it’s the only possible map, just that the directions don’t fight each other.',
            f"One of the longest north-to-south chains the links support, counting inferred ones, is: {L(ns_chain[0])}.",
            f"One of the longest east-to-west chains is: {L(ew_chain[0])}.",
            (f"No chain of directions loops back on itself: following the links never puts a place north of itself or east of itself." if not ctx['cyc']['ns_all'] and not ctx['cyc']['ew_all'] else f"Some chains of directions loop back on themselves: {len(ctx['cyc']['ns_all'])} north-south and {len(ctx['cyc']['ew_all'])} east-west.")
            + (f" The approximate map on the Map tab places every location so that all {ctx['nns']} north-south and all {ctx['new']} east-west links hold at once." if ctx['viol'] == [0, 0] or tuple(ctx['viol'][:2]) == (0, 0) else f" The approximate map on the Map tab breaks {ctx['viol'][0]} north-south and {ctx['viol'][1]} east-west links."),
            "Caveat: the text gives few absolute directions. Most are “A is north of B” pairs, so this is a test for contradictions, not a proof that the map is unique."],
        rows=[dict(label='Desolation is north of Bountiful', v=['ALMA 22:30', 'ALMA 22:31']),
              dict(label='Zarahemla is south of Bountiful', v=['HELAMAN 1:22', 'HELAMAN 1:23']),
              dict(label='The Lamanite land is south of Zarahemla', v=['ALMA 22:27', 'ALMA 50:7']),
              dict(label='Antionum is east of Zarahemla and south of Jershon', v=['ALMA 31:3']),
              dict(label='Jershon is south of Bountiful, on the east sea', v=['ALMA 27:22'])]))

    T.append(dict(
        id='D2', group='Direction', verdict='consistent',
        title='The Text Uses “Up” and “Down” Consistently',
        summary=f"Across {sum(len(x[2]) for x in ctx['UPDOWN'])} verses, \u201cup\u201d and \u201cdown\u201d are used consistently, apart from one short walk down a hill."  ,
        detail=['People in the book go “up” to some places and “down” to others, which hints at which land sits higher. Many writers use these words, so they could easily mix them up.',
            'They’re remarkably steady: you go “up” toward Nephi and “down” toward Zarahemla. The one exception is a short walk down from a hill. No verse gives a height, so higher ground around Nephi is still just a reading of the words.',
            "The rows below list every verse, found by reading each chapter, where a person or army goes “up” or “down” to or from a place. Verses where only a message travels, such as the complaint that “came up unto the land of Zarahemla” (3 Nephi 6:25), do not count.",
            "Nephi and Zarahemla are the two places with the most examples. Travel to Nephi is “up” and travel out of it is “down”; travel to Zarahemla is “down” and travel out of it is “up.”",
            "The one reversal: in Mosiah 7:5-6, Ammon’s party stops at a hill north of Shilom and then goes “down into the land of Nephi.” The text does not say how high the hill is, but going down from a hilltop into the land below is the ordinary sense of the word, and it does not reverse the pattern between the two lands.",
            "Desolation follows the same pattern: the Lamanites “come down” against it (Mormon 3:7-8, 4:19), and the Nephites “go up” out of it toward the Lamanites (Mormon 4:1).",
            "The seashore: Teancum marches “down near the seashore” toward Mulek (Alma 52:22), and the Lamanites flee “down upon the borders by the seashore” to the land of Moroni (Alma 62:32). Going down to a coast fits both.",
            "Mountains and hills use the words plainly: Amalickiah goes “up into the mount” Antipas and asks Lehonti to “come down” (Alma 47:10-12), and the robbers “come down” from the hills and mountains (3 Nephi 4:1). Neither verse names one of the places on this site, so the list below leaves both out.",
            "Idiom: “go up to battle” works for either side. The Lamanites “came up” against Zeniff’s people and his people “went up” against them on the same field north of Shilom (Mosiah 10:8-10). The test leaves battle phrases without a destination out.",
            "Some verses cannot test the pattern. Armies come “up unto the land of Moron” (Ether 7:5, 14:11), but the text never places their starting points. The Jaredites go “down into the valley which was northward” (Ether 1:42, 2:1), but nothing else locates the land of the tower.",
            "Old World: Lehi “came down” to the borders near the Red Sea when he left Jerusalem (1 Nephi 2:4-5), and his sons go “up” to Jerusalem and “down” from it to the family’s land and the camp in the wilderness (1 Nephi 3-7). The text itself gives no heights or compass directions for these places."],
        rows=[dict(label=f"{UD_LABEL.get((d, pl), d + ' ' + pl)}: {sense}", v=vs) for d, pl, vs, sense in ctx['UPDOWN']]))

    T.append(dict(
        id='D3', group='Direction', verdict='consistent',
        title='Every River Sidon Crossing Puts Places on the Right Bank',
        summary='Everyone stays on the correct side of the river Sidon.',
        detail=['The Sidon is the main landmark in the war chapters, and the battle movements only make sense if each city stays on one bank. Alma 43 even has the Lamanites go “by the head” of the river and then still need to cross it.',
            'Every crossing agrees on which side each place is. The “head” of Sidon seems to mean the upper river, which you can cross, as Alma 56:25 shows. Only a few banks are stated outright, and the rest come from following the story.',
            "No place sits on both banks, and no journey crosses the river the wrong way for its endpoints.",
            "Two independent battle accounts agree. In Alma 16 the Lamanites who raided Ammonihah cross the Sidon “in the south wilderness, away up beyond the borders of the land of Manti,” and the Nephites meet them on the east side. In Alma 43 Lamanites coming from Antionum go round by the head of the Sidon and must cross the river to reach Manti. Both accounts put the crossing on the upper river near Manti, with the Lamanites using the wilderness east of the river. Only Alma 43 places Manti on the west side, and it does so through the story, not in a direct statement.",
            "Alma 22:27 has the dividing strip run “through the borders of Manti, by the head of the river Sidon,” so Manti lies near the southern line. That fits Alma 17:1, where Alma travels “southward” from Gideon to reach it.",
            "Alma 43:31-35 adds a hill on the east bank. Moroni hides part of his army east and south of the hill Riplah and the rest “on the west of the river Sidon.” The Lamanites pass Riplah, then begin to cross the river toward Manti, and Lehi's men close in “on the east of the river Sidon” (43:53)."],
        rows=[dict(label='Hill Amnihu is east of the Sidon, and the Nephites cross the river back to Zarahemla', v=['ALMA 2:15', 'ALMA 2:26', 'ALMA 2:27']),
              dict(label='Zarahemla to Gideon is “over upon the east of the river Sidon”', v=['ALMA 6:7']),
              dict(label='Melek is on the west of the Sidon', v=['ALMA 8:3']),
              dict(label='Gideon south to Manti', v=['ALMA 17:1']),
              dict(label='Raiders cross the Sidon “beyond the borders of Manti”; Zoram meets them on the east side', v=['ALMA 16:6', 'ALMA 16:7']),
              dict(label='Lamanites go round the head of the Sidon to reach Manti; Moroni waits on the west bank, Lehi on the east', v=['ALMA 43:22', 'ALMA 43:27', 'ALMA 43:32', 'ALMA 43:35', 'ALMA 43:53']),
              dict(label='Hill Riplah: the Lamanites pass it, then cross the river', v=['ALMA 43:31', 'ALMA 43:34', 'ALMA 43:35']),
              dict(label='“cross the head of Sidon, over to the city of Nephihah”', v=['ALMA 56:25']),
              dict(label='The strip runs “through the borders of Manti, by the head of the river Sidon”', v=['ALMA 22:27'])]))

    T.append(dict(
        id='D4', group='Direction', verdict='consistent',
        title='Two “Sea to Sea” Lines: The Strip in the South, the Neck in the North',
        summary='The book has two sea-to-sea lines and doesn’t mix them up.',
        detail=['One divides the Lamanites from the Nephites, and the other joins the land northward to the land southward. Between them they shape the whole map, so blurring them would leave Zarahemla and Bountiful with nowhere to go.',
            'The text keeps them distinct. The southern one is a “narrow strip” of wilderness, the northern one is a neck or pass, and Zarahemla and Bountiful sit in between.',
            "Alma 22:27 describes the strip as wilderness dividing the Lamanite kingdom from Zarahemla. Alma 22:32, 50:34, and Ether 10:20 describe a narrow neck or pass between the land northward and the land southward, with the sea close by. Alma 50:34 puts the sea “on the west and on the east.”",
            "The text does not mix up the terms: “narrow strip” appears once, only for the southern wilderness (Alma 22:27), and, as names for a strip of land, “neck,” “pass,” and “passage” appear only for the northern line (Alma 22:32, 50:34, 52:9, 63:5, Ether 10:20, Mormon 2:29, 3:5).",
            "3 Nephi 3:23 names the stretch between them: Zarahemla, “the land which was between,” and then the line between Bountiful and Desolation.",
            "Alma 22:33 says the Nephites held Bountiful “from the east unto the west sea,” which fits a narrow band at the neck. In Alma 63:5-6, Hagoth’s ship is launched into the west sea by the neck, and those aboard take “their course northward,” which suggests the west sea reaches north of the neck.",
            "Helaman 3:8 speaks of a “sea south” and a “sea north” as well as the west and east seas. Everywhere else only the east and west seas bound the land. It may be a figure of speech for the whole land or a mention of waters the text never places. Either way, it does not conflict with the two lines."],
        rows=[dict(label='Narrow strip of wilderness, sea east to sea west, south of Zarahemla', v=['ALMA 22:27', 'ALMA 50:11']),
              dict(label='Narrow neck: Bountiful (south) and Desolation (north)', v=['ALMA 22:31', 'ALMA 22:32']),
              dict(label='Narrow pass “by the sea, on the west and on the east”', v=['ALMA 50:34']),
              dict(label='Hagoth builds his ship at the neck and launches it into the west sea', v=['ALMA 63:5']),
              dict(label='The Jaredites build a great city “by the narrow neck... where the sea divides the land”', v=['ETHER 10:20']),
              dict(label='Mormon: city Desolation “by the narrow pass which led into the land southward”', v=['MORMON 3:5'])]))

    T.append(dict(
        id='D5', group='Direction', verdict='consistent',
        title='The East-Coast Cities Fit One Coastline',
        summary='The cities on the east coast can all be placed along one shoreline.',
        detail=['The eastern war moves city by city, so their order decides whether the campaigns make sense. Much of that order is never stated, and one battle account could put a city on the wrong side of another.',
            'One lineup from Moroni up to Bountiful works for every account. How Jershon relates to the six captured cities is still an open question.',
            "Alma 51:26 lists six cities the Lamanites took, all “on the east borders by the seashore,” and Alma 51:28 has them march on to “the borders of the land Bountiful.” When they turn back, they retreat into Mulek (Alma 52:2). Alma 52:20 speaks of “the plains between the two cities,” and in Alma 52:23-27 Teancum retreats “down by the seashore, northward” until the pursuers come near Bountiful. As such, Bountiful lies north of Mulek; the text implies this but does not state it.",
            "Alma 27:22 says Jershon joins Bountiful from the south, and Alma 31:3 puts Antionum south of Jershon. Alma 50:13 puts Moroni at the south line. The six cities and Jershon must share the same stretch of coast.",
            "The text leaves this open but does not contradict itself: the text does not say whether those cities are inside Jershon or a separate band.",
            "Alma 50:15 builds Lehi “on the north” without saying north of what. Alma 62:30-32 points to the order: Moroni goes from Nephihah to the land of Lehi and pursues the Lamanites until they flee “down upon the borders by the seashore” to the land of Moroni. The map marks Lehi north of Moroni as inferred."],
        rows=[dict(label='City Moroni by the east sea, on the south by the Lamanite line', v=['ALMA 50:13']),
              dict(label='Nephihah between Moroni and Aaron; Lehi built “on the north”', v=['ALMA 50:14', 'ALMA 50:15']),
              dict(label='Six cities on the east borders by the seashore', v=['ALMA 51:26']),
              dict(label='Mulek, then the borders of Bountiful', v=['ALMA 51:28', 'ALMA 52:2', 'ALMA 52:23']),
              dict(label='Jershon joins Bountiful from the south; Antionum is south of Jershon', v=['ALMA 27:22', 'ALMA 31:3']),
              dict(label='Lamanites chased from the land of Lehi down the coast to the land of Moroni', v=['ALMA 62:30', 'ALMA 62:32'])]))

    # ------------------------------------------------------------ DISTANCE
    T.append(dict(
        id='N1', group='Distance', verdict='minor tension',
        title='The Neck: “A Day and a Half” or “A Day”?',
        summary='The narrow neck is a day and a half wide in one verse and a day in another.',
        detail=['This sets the scale for the skinniest part of the land. If both verses measure the same line, one figure is half again as large as the other, which is a real tension.',
            'They may not be the same line. Helaman 4 describes a defensive line inside Bountiful, which could differ from the boundary in Alma 22. A rounded number or an uneven neck could also explain it, but the text doesn’t say.',
            "This is the only place where the text gives two numbers for what may be the same distance."],
        rows=[dict(label='Bountiful-Desolation line: a day and a half', v=['ALMA 22:32']),
              dict(label='Nephite fortified line, west sea to east: a day', v=['HELAMAN 4:6', 'HELAMAN 4:7'])]))

    T.append(dict(
        id='N2', group='Distance', verdict='consistent',
        title='Nephi to Zarahemla: About 21 Days on One Route, 40 When Lost',
        summary='One trip takes 21 days and another takes 40, but the second group was lost.',
        detail=['These are our best numbers for how far Nephi is from Zarahemla, and 40 is nearly double 21.',
            'Alma’s people take 8 days, then 1, then 12. Ammon’s group “knew not the course” and wandered. The text doesn’t say Alma’s route was a straight one, either.',
            "Mosiah 23:3 gives eight days from Mormon to Helam. Mosiah 24:20 adds a full day to the valley of Alma, and 24:25 twelve days from there to Zarahemla. A route of about 21 days therefore exists; the text does not state that it is direct (the Lamanites came upon Helam only while they were lost, Mosiah 23:35-37).",
            "Supporting detail: the Lamanites who chased Limhi's people lost the trail after two days (Mosiah 22:16), wandered “many days,” and ended up at Amulon and then Helam, where they had to ask Alma “the way which led to the land of Nephi.” Helam being hard to find fits the 21-day route not being a direct one, though the text does not say so.",
            "Mosiah 7:4-5 gives forty days for Ammon's sixteen men, with the explicit reason that they “knew not the course.” A lost party taking twice as long as a guided one is no conflict.",
            "The text gives Zeniff's party (Mosiah 9:4), Limhi's people, and Mosiah's sons only “many days.” A 21-day route is a reasonable reading of “many.”"],
        rows=[dict(label='Mormon to Helam: eight days', v=['MOSIAH 23:3']),
              dict(label='First day: to the valley of Alma', v=['MOSIAH 24:20']),
              dict(label='Wilderness to Zarahemla: twelve days', v=['MOSIAH 24:25']),
              dict(label='Pursuers lose the trail after two days; later lost and must ask the way to Nephi', v=['MOSIAH 22:16', 'MOSIAH 23:30', 'MOSIAH 23:35', 'MOSIAH 23:36']),
              dict(label="Ammon's party: forty days, lost", v=['MOSIAH 7:4', 'MOSIAH 7:5']),
              dict(label="Zeniff's party, Limhi's people, and Mosiah's sons: “many days”", v=['MOSIAH 9:4', 'MOSIAH 22:13', 'ALMA 17:9'])]))

    T.append(dict(
        id='N3', group='Distance', verdict='consistent',
        title='Melek to Ammonihah: Three Days North',
        summary='Ammonihah is three days north of Melek, and nothing else says otherwise.',
        detail=['This is one of the few places where we get both a distance and a direction, so later movements could easily clash with it.',
            'They fit a city north of Melek near the wilderness, though we don’t learn exactly where it sits beside that wilderness.',
            "Alma 8:3 puts Melek west of the Sidon, by the wilderness border. Alma 8:6 puts Ammonihah three days north. Alma 8:18 has Alma re-enter “by the way which is on the south of the city of Ammonihah.” He had set out toward the city of Aaron (Alma 8:13), and the text does not say in which direction that lay.",
            "The Lamanites reach Ammonihah “upon the wilderness side” (Alma 16:2) and later approach it again (Alma 49:1). That fits a city near the wilderness border, like Melek (Alma 8:3), though the text does not say where Ammonihah lies relative to that border."],
        rows=[dict(label='Melek: west of Sidon', v=['ALMA 8:3']),
              dict(label='Ammonihah: three days north of Melek', v=['ALMA 8:6']),
              dict(label='Alma re-enters by the south road', v=['ALMA 8:18']),
              dict(label='Lamanites attack from the wilderness side', v=['ALMA 16:2'])]))

    T.append(dict(
        id='N4', group='Distance', verdict='consistent',
        title='The Old World Route Has No Reversals',
        summary='The Old World journey never doubles back.',
        detail=['It’s the only route in the book with a string of compass directions, so a sudden reversal would make it hard to follow.',
            'There’s just one turn: the family goes nearly south-southeast and then nearly eastward to the sea. The project doesn’t try to match this to real places.',
            "The text gives the whole overland trip as eight years in the wilderness (1 Nephi 17:4), which is a duration and not comparable to the day counts."],
        rows=[dict(label='Three days; valley by a river; near the Red Sea', v=['1 NEPHI 2:5', '1 NEPHI 2:6']),
              dict(label='Four days nearly south-southeast to Shazer', v=['1 NEPHI 16:13']),
              dict(label='Same course to Nahom', v=['1 NEPHI 16:33', '1 NEPHI 16:34']),
              dict(label='Nearly eastward to Bountiful by the sea', v=['1 NEPHI 17:1', '1 NEPHI 17:5', '1 NEPHI 17:6']),
              dict(label='Eight years in the wilderness', v=['1 NEPHI 17:4'])]))

    # ------------------------------------------------------------ CROSS-REFERENCE
    T.append(dict(
        id='X1', group='Cross-reference', verdict='consistent',
        title='Where Did the Mulekites First Land? The Text Answers It',
        summary='The Mulekites land in the north and then move south.',
        detail=['Where they landed explains how they could come across the last Jaredite. But Omni 1:16 says they “had dwelt there from that time forth” where Mosiah found them, which sounds like they never lived anywhere else.',
            'Alma 22 fills in the step: they landed in the north and then came up into the south wilderness. Omni looks like the short version, and its mention of Coriantumr fits a northern landing.',
            "Alma 22:31 opens with the move: “they came from there up into the south wilderness.” That this wilderness is Bountiful, and that the move led on to Zarahemla, follows from the story, and the site marks both links as inferred. The “they” follows directly from “the people of Zarahemla... the place of their first landing,” so it refers to them.",
            "Omni 1:16 says they were brought “into the land where Mosiah discovered them; and they had dwelt there from that time forth.” Read against Alma 22:31, “the land” is the land in general and the dwelling is from their arrival in it, with the move south left out.",
            "This also explains Omni 1:21: the people of Zarahemla were the ones who “discovered” the last Jaredite, Coriantumr, which fits their having landed in the north."],
        rows=[dict(label='“the place of their first landing” (north, by Desolation)', v=['ALMA 22:30']),
              dict(label='“they came from there up into the south wilderness”', v=['ALMA 22:31']),
              dict(label='“the Lord did bring Mulek into the land north”', v=['HELAMAN 6:10']),
              dict(label='“into the land where Mosiah discovered them; and they had dwelt there from that time forth”', v=['OMNI 1:16']),
              dict(label='Coriantumr “was discovered by the people of Zarahemla”', v=['OMNI 1:21'])]))

    T.append(dict(
        id='X2', group='Cross-reference', verdict='consistent',
        title='Four Passages Describe the Northern Land the Same Way',
        summary='Four writers describe a northern land full of water.',
        detail=['Accounts that sit centuries apart in the story could easily paint very different country, with one of them dry and another wet.',
            'All of them mention many or large waters, and Helaman adds that timber was scarce and people built with cement.',
            "Limhi says his scouts traveled “in a land among many waters” (Mosiah 8:8). Alma 50:29 calls the land northward “covered with large bodies of water.” Helaman 3:4 says the migrants reached “large bodies of water and many rivers.” Mormon 6:4 puts Cumorah in “a land of many waters, rivers, and fountains.”",
            "Helaman 3:5-11 explains the timber and cement detail in the same land, and Helaman 3:10 says people shipped timber north, which fits a land reachable by sea."],
        rows=[dict(label='Scouts: “a land among many waters”', v=['MOSIAH 8:8']),
              dict(label='Land northward “covered with large bodies of water”', v=['ALMA 50:29']),
              dict(label='“large bodies of water and many rivers”; cement houses', v=['HELAMAN 3:4', 'HELAMAN 3:7']),
              dict(label='Timber shipped north', v=['HELAMAN 3:10']),
              dict(label='Cumorah: “a land of many waters, rivers, and fountains”', v=['MORMON 6:4'])]))

    T.append(dict(
        id='X3', group='Cross-reference', verdict='consistent',
        title='The Southern Wilderness Is Full of Game in Both Jaredite and Nephite Accounts',
        summary='Jaredite and Nephite writers both describe the south as game country.',
        detail=['The two histories share some of the same ground, which gives us a chance to compare. One could show towns where the other shows wilderness.',
            'Both describe a wilderness where animals came down from the north, and Ether 9:31 says it’s the land the Nephites called Zarahemla.',
            "Two authors, about the same stretch of land, separated by many centuries of narrative, agree on the detail that animals moved south from the north.",
            "Ether 9:31 even says this southern land was “called by the Nephites Zarahemla,” which agrees with Zarahemla being south."],
        rows=[dict(label='Flocks flee toward the land southward, “called by the Nephites Zarahemla”', v=['ETHER 9:31', 'ETHER 9:32']),
              dict(label='Land southward kept “for a wilderness, to get game”', v=['ETHER 10:19', 'ETHER 10:21']),
              dict(label='Bountiful: a wilderness “filled with all manner of wild animals,” some from the north', v=['ALMA 22:31'])]))

    T.append(dict(
        id='X4', group='Cross-reference', verdict='consistent',
        title='The Scouts: Did They Think They Had Found Zarahemla?',
        summary='The scouts didn’t find Zarahemla, though they thought they had.',
        detail=['Their mistake says something about how the lands fit together. One verse says they “found not” Zarahemla, and another says they supposed they had.',
            'One is Limhi looking back after Ammon arrives, and the other is what the scouts believed at the time. Heading north from Nephi, they simply passed Zarahemla and ended up in the land of bones.',
            "The geography explains the mistake. The scouts start from Nephi, south of Zarahemla, so finding Zarahemla means going north. The land of bones lies “in the land northward” (Omni 1:22), which Alma 22:30-31 puts beyond Bountiful. They had gone past Zarahemla without finding it, which fits Mosiah 21:25, where they “were lost in the wilderness.”"],
        rows=[dict(label='“found not the land of Zarahemla”', v=['MOSIAH 8:8']),
              dict(label='“having supposed it to be the land of Zarahemla”', v=['MOSIAH 21:25', 'MOSIAH 21:26']),
              dict(label='The land of bones lies in the north, past Zarahemla and Bountiful', v=['OMNI 1:22', 'ALMA 22:30', 'ALMA 22:31'])]))

    T.append(dict(
        id='X5', group='Cross-reference', verdict='consistent',
        title='The Mormon-Era Retreat and Treaty Fit the Earlier Geography',
        summary='Mormon’s retreat fits the geography from centuries before.',
        detail=['Mormon is writing long after the events in Alma, so his account is a good check on whether the land stays put. The narrow pass or Desolation could turn up somewhere new.',
            'They don’t. The retreat heads north, the treaty splits the land at the narrow passage, and Desolation sits by that pass near the sea.',
            "Mormon 2:3-6 retreats “towards the north countries” through Angola, David, and Joshua, which is in the borders west by the seashore. Mormon 2:20 reaches Shem “northward.” Mormon 2:29 splits the land at the narrow passage: Nephites north, Lamanites south.",
            "Mormon 3:5 then places city Desolation in the borders by that same pass, and Mormon 4:3 puts the city Teancum near it on the seashore. This agrees with Alma 22:30-32, 52:9, and 63:5.",
            "Mormon 3:8 says the Lamanite dead from the fighting at Desolation went into the sea, which fits a city by the narrow pass with the sea close by."],
        rows=[dict(label='Retreat to Angola, David, Joshua (west by the seashore)', v=['MORMON 2:3', 'MORMON 2:4', 'MORMON 2:5', 'MORMON 2:6']),
              dict(label='Shem, northward', v=['MORMON 2:20']),
              dict(label='Treaty: land northward to the narrow passage', v=['MORMON 2:29']),
              dict(label='Desolation by the narrow pass; Teancum by the seashore near it; the dead go into the sea', v=['MORMON 3:5', 'MORMON 3:8', 'MORMON 4:3'])]))

    T.append(dict(
        id='X6', group='Cross-reference', verdict='consistent',
        title='Hill Ramah (Jaredite) and Hill Cumorah (Nephite) Are One Hill',
        summary='The Jaredite hill Ramah and the Nephite hill Cumorah are the same hill.',
        detail=['It’s where both histories come to an end. With two names, you could take them for two places.',
            'Ether 15:11 says plainly that Ramah is where Mormon hid the records. There’s a smaller puzzle about the name Shim showing up before Ammaron says the hill “shall be called” that. Moroni may just be using the later name, though he doesn’t say.'],
        rows=[dict(label='Ramah is where Mormon hid the records', v=['ETHER 15:11']),
              dict(label='Mormon hides them in Cumorah', v=['MORMON 6:6']),
              dict(label='Cumorah: a land of many waters', v=['MORMON 6:4']),
              dict(label="Omer's route: Shim, the place of destruction, then east to Ablom", v=['ETHER 9:3']),
              dict(label='Hill Shim is in the land Antum, near Jashon', v=['MORMON 1:3', 'MORMON 2:17'])]))

    # ------------------------------------------------------------ NAMING
    T.append(dict(
        id='M1', group='Naming', verdict='note',
        title='Reused Names for Different Places',
        summary='Some names belong to more than one place, which can trip you up.',
        detail=['You need to know which place a name means to follow the geography. Lehi and Mulek, for example, name both big regions and coastal cities.',
            'It can look like one place is in two spots, but the context shows these are separate uses of the same name. Some double as people’s names, too.',
            "Helaman 6:10 says people called the whole land south Lehi and the whole land north Mulek. Yet “Lehi” is also a city on the Nephite east coast (Alma 50:15), and “Mulek” is a city on that same coast near Bountiful (Alma 51:26, 52:20-27), while the Mulek of Helaman 6:10 is the whole land north of the neck.",
            "“Jerusalem” is also a Lamanite city near the borders of Mormon (Alma 21:1-2). “Bountiful” is both the land by the sea at the neck and the place by the sea Irreantum in the Old World (1 Nephi 17:5). “Gideon,” “Manti,” “Nephi,” “Moroni,” “Aaron,” “Noah,” “Teancum,” “Mormon,” and “Helam” are people as well as places.",
            "More reused names: “Onidah” is a hill in Antionum (Alma 32:4) and a Lamanite place of arms (Alma 47:5); “Gilgal” is a Jaredite valley (Ether 13:27) and a Nephite city (3 Nephi 9:6); “Laman” is a river in the Old World (1 Nephi 2:8) and a city (3 Nephi 9:10); and “Jordan” is the Old World river (1 Nephi 17:32) and a Nephite city (Mormon 5:3)."],
        rows=[dict(label='Land south called Lehi, land north called Mulek', v=['HELAMAN 6:10']),
              dict(label='City Lehi, “in the north by the borders of the seashore”', v=['ALMA 50:15']),
              dict(label='City Mulek on the east borders by the seashore', v=['ALMA 51:26']),
              dict(label='Lamanite city Jerusalem, joining the borders of Mormon', v=['ALMA 21:1', 'ALMA 21:2']),
              dict(label='Old World Bountiful by the sea Irreantum', v=['1 NEPHI 17:5']),
              dict(label='Onidah: a hill in Antionum and a Lamanite place of arms', v=['ALMA 32:4', 'ALMA 47:5']),
              dict(label='Gilgal, Laman, and Jordan: each both a city and an earlier place', v=['ETHER 13:27', '3 NEPHI 9:6', '1 NEPHI 2:8', '3 NEPHI 9:10', '1 NEPHI 10:9', 'MORMON 5:3'])]))

    T.append(dict(
        id='M2', group='Direction', verdict='consistent',
        title='Around the First City of Nephi: The Statements Agree',
        summary='The details around the city of Nephi fit one layout.',
        detail=['This small area gets described more than most, which makes it a good close-up check. There are hills, towers, routes, and armies both north and south of Shilom.',
            'It can sound as if things are on two sides at once, but the armies come at different times, and one layout holds everything.',
            "King Noah's tower near the temple overlooks both Shilom and Shemlon (Mosiah 11:12), and Lamanites appear “within the borders” at Shemlon (Mosiah 19:6).",
            "The hill north of Shilom is the same hill in Mosiah 7:5, 7:16, and 11:13.",
            "Zarahemla lies north of Nephi, and the trips between them fit that. Ammon's party, coming from Zarahemla, reaches the hill north of Shilom before it goes down into the land of Nephi (Mosiah 7:5-6). Limhi's people, leaving Nephi, go “round about the land of Shilom in the wilderness” and then turn toward Zarahemla (22:11).",
            "Mosiah 11:13 adds that the hill “had been a resort for the children of Nephi at the time they fled out of the land,” meaning a place they went for safety. The verse does not say which flight it means. The one led by the first Mosiah, which ended in Zarahemla (Omni 1:12-13), fits well."],
        rows=[dict(label='Hill north of Shilom (Ammon pitches his tents there)', v=['MOSIAH 7:5', 'MOSIAH 7:16']),
              dict(label="Noah's tower near the temple overlooks Shilom and Shemlon; a second tower stands on the hill north of Shilom", v=['MOSIAH 11:12', 'MOSIAH 11:13']),
              dict(label='Lamanite host “on the south of the land of Shilom” and later “upon the north”', v=['MOSIAH 9:14', 'MOSIAH 10:8']),
              dict(label='Ammon arrives from Zarahemla at the hill north of Shilom, then goes down into Nephi', v=['MOSIAH 7:5', 'MOSIAH 7:6']),
              dict(label="Limhi's people go around Shilom on the way to Zarahemla", v=['MOSIAH 22:8', 'MOSIAH 22:11']),
              dict(label='An earlier flight out of the land used the same hill; the first Mosiah leads people from Nephi to Zarahemla', v=['MOSIAH 11:13', 'OMNI 1:12', 'OMNI 1:13'])]))

    T.append(dict(
        id='D7', group='Direction', verdict='consistent',
        title='Why the Lamanites Could Reach Ammonihah',
        summary='There’s a plausible way for a southern army to reach Ammonihah.',
        detail=['This raid wipes out a whole city, yet Ammonihah is three days north of Melek and the land of Nephi is far to the south. You’d think an army would have to cross a lot of Nephite land first.',
            'The answer seems to be the wilderness along the west, where Lamanites live. The raid comes in “upon the wilderness side,” though the text never spells out the route.',
            "Alma 8:3 puts Melek “on the west by the borders of the wilderness,” and Alma travels north from there to Ammonihah (8:6). Alma 22:28, in a chapter about something else, says Lamanites lived in tents “on the west of the land of Zarahemla, in the borders by the seashore.”",
            "The raid of the eleventh year comes in “upon the wilderness side,” and it destroys the city before the Nephites can raise an army large enough to stop it (Alma 16:2-3). In the nineteenth year another army finds the city fortified, retreats “into the wilderness,” and marches from there to the land of Noah (49:12).",
            "Alma 25:2 tells the first raid from the Lamanite side and says the armies went “into the borders of the land of Zarahemla,” which also puts Ammonihah at the edge of Nephite land.",
            "The text never says outright that Ammonihah lies in the west or which way the armies came. Both points follow from Melek's place by the western wilderness and from the wilderness beside Ammonihah."],
        rows=[dict(label='Melek lies on the west by the wilderness; Ammonihah is three days north', v=['ALMA 8:3', 'ALMA 8:6']),
              dict(label='Lamanites live in the wilderness west of the land of Zarahemla', v=['ALMA 22:28']),
              dict(label='Eleventh year: the raid comes in “upon the wilderness side”', v=['ALMA 16:2', 'ALMA 16:3']),
              dict(label='The same raid from the Lamanite side', v=['ALMA 25:1', 'ALMA 25:2']),
              dict(label='Nineteenth year: the army turns back into the wilderness and marches to Noah', v=['ALMA 49:1', 'ALMA 49:12'])]))

    T.append(dict(
        id='X10', group='Cross-reference', verdict='consistent',
        title='One View from Nephi, Three Scenes',
        summary='The view from the tower works in all three scenes.',
        detail=['The tower connects the layout around the city of Nephi with what happens under Noah and Limhi. A later scene could have someone spot something that should be out of sight.',
            'Each time the trouble comes from the direction of Shemlon, which the tower overlooks. We aren’t told which tower Limhi used, so that detail stays open.',
            "The first scene only describes a building project (Mosiah 11:12). The second depends on that view: Gideon chases Noah up “the tower which was near the temple,” and Noah saves his own life by pointing to the army in the borders of Shemlon (19:5-8).",
            "In the third scene the threat again has a tie to Shemlon. Noah's priests carry off Lamanite daughters from a gathering place there (20:1-5), the Lamanites blame Limhi's people, and Limhi sees them prepare for war in time to set an ambush (20:6-9).",
            "Mosiah 20:8 does not say which tower Limhi used or which land he saw. Noah had also built a tower on the hill north of Shilom (11:13). The tower near the temple fits best, since Limhi's people lived in the city of Nephi (21:1), but the text leaves the point open."],
        rows=[dict(label='Noah builds the tower, which overlooks Shilom and Shemlon', v=['MOSIAH 11:12']),
              dict(label='Noah climbs the tower near the temple and sees the army toward Shemlon', v=['MOSIAH 19:5', 'MOSIAH 19:6', 'MOSIAH 19:7', 'MOSIAH 19:8']),
              dict(label="Noah's priests take Lamanite daughters from Shemlon", v=['MOSIAH 20:1', 'MOSIAH 20:5', 'MOSIAH 20:6']),
              dict(label='Limhi sees the war preparations from the tower', v=['MOSIAH 20:8', 'MOSIAH 20:9'])]))
    T.insert(5, dict(
        id='N0', group='Distance', verdict='note',
        title='Every Travel-Time Number in the Text',
        summary='The book gives very few travel times, so there isn’t much that could clash.',
        detail=['Day counts are the only measure of distance we get. If two routes between the same places didn’t fit, that would be a real problem.',
            'There are only twelve numbers in the whole book, and only the width of the neck gets two. That means most distances can’t contradict each other, but they can’t back each other up either.',
            "A search checked every verse for a number followed by “day,” “days,” or “day's” near travel words. The list: 1 Nephi 2:6 (3 days), 16:13 (4 days), Mosiah 7:4 (40 days, lost), 22:16 (2-day pursuit), 23:3 (8 days), 24:20 (one day, “traveled all day”), 24:25 (12 days), Alma 2:19-20 (a day's pursuit from Amnihu to the valley of Gideon), Alma 8:6 (3 days), Alma 22:32 (a day and a half), Helaman 4:7 (a day), Ether 6:11 (344 days at sea). Everything else is “many days” or a duration of a battle or a stay.",
            "Mosiah 23:3, 24:20, and 24:25 chain into one route (21 days), but no other route connects the same endpoints with a number, so there is nothing to check them against.",
            "Left out because they are not trips between two places: the storm that drives Lehi's ship back for three and then four days (1 Nephi 18:13-15), and Helaman's flight “all that day into the wilderness” with no named end (Alma 56:40)."],
        rows=[dict(label='Old World', v=['1 NEPHI 2:6', '1 NEPHI 16:13']),
              dict(label='Nephi to Zarahemla region', v=['MOSIAH 7:4', 'MOSIAH 22:16', 'MOSIAH 23:3', 'MOSIAH 24:20', 'MOSIAH 24:25']),
              dict(label='Amnihu to the valley of Gideon: a day of pursuit', v=['ALMA 2:19', 'ALMA 2:20']),
              dict(label='Melek to Ammonihah', v=['ALMA 8:6']),
              dict(label='Across the neck', v=['ALMA 22:32', 'HELAMAN 4:7']),
              dict(label='Jaredite crossing', v=['ETHER 6:11'])]))

    T.append(dict(
        id='X7', group='Cross-reference', verdict='tension',
        title='Nephihah: Taken in Alma 51, or Held Until Alma 59?',
        summary='Alma 51 seems to say the Lamanites took Nephihah right after saying they didn’t attack it. The text does not fully resolve the question.',
        detail=['Whether Nephihah stays in Nephite hands affects the whole eastern war. Alma 51:25 says Amalickiah wouldn’t go against it, but the next verse names it among the cities he took, and later chapters treat it as Nephite until Alma 59.',
            'Nothing in the text settles it. The simplest explanation is that the name slipped into that list by mistake, since it’s the only city there that the later chapters contradict.',
            "The clash sits inside one continuous passage. 51:25 describes the method: keep the army down by the seashore and leave a garrison in each city taken. 51:26 opens “And thus he went on,” meaning by that method, and then names the one city 51:25 said he avoided.",
            "The rest of the 51:26 list checks out against later chapters. The Lamanites take Moroni, which is not on the list, in 51:23, and it is still their base in 62:25 and 62:32-34. They hold Mulek until Moroni retakes it (52:2, 52:26), and they hold Gid until Alma 55. Morianton is still a Lamanite stronghold in 55:33. Lehi is still Lamanite when Moroni marches on it after Nephihah (62:30). The text never mentions Omner again. Only Nephihah breaks the pattern.",
            "Positive evidence that Nephihah stayed Nephite. 51:24: refugees from Moroni flee to it. 56:25, in Helaman's account of the 26th-27th years: the western Lamanites hold back, and “neither durst they cross the head of Sidon, over to the city of Nephihah,” which makes most sense if the city was not theirs. 59:5: its people are “gathered together from the city of Moroni and the city of Lehi and the city of Morianton,” the very cities the Lamanites took. 59:9: Moroni thought it “easier to keep the city from falling... than to retake it,” which assumes it had not fallen. 59:11: only at this point is it “lost.”",
            "The case does not rest on silence. The text records no recapture of Nephihah between Alma 51 and 59, but that alone is weak evidence. The book also never narrates the retaking of Morianton or Omner, and for Lehi it says only that the Lamanites fled as Moroni came and that he pursued them “from city to city” (62:30-32). The positive statements above carry the case.",
            "Readings that would reconcile it, none stated in the text: (1) 51:26 is a summary list of the region, and the writer included “the city of Nephihah” by mistake, which is the simplest fit, since it is the only entry the later chapters contradict; (2) Nephihah fell soon after 51:25, and the Nephites retook it, without the text saying so, before Helaman's 26th-27th-year report, a window of about a year; (3) 50:14 calls it “the city, or the land, Nephihah,” so the Lamanites might have taken part of the land and not the city. But 51:26 says “the city of Nephihah” outright, so this reading is weak.",
            "Location side-note: 51:26 calls all six cities “on the east borders by the seashore.” 51:25 contrasts Nephihah with the seashore, 50:14 puts it between Moroni and Aaron without mentioning the sea, and 62:25 has Lamanites flee from Nephihah “into the land of Moroni, which was in the borders by the seashore.” Nephihah is again the outlier in that list."],
        rows=[dict(label='Nephihah founded between Moroni and Aaron', v=['ALMA 50:13', 'ALMA 50:14']),
              dict(label='Moroni falls; its people flee to Nephihah; Lehi prepares', v=['ALMA 51:23', 'ALMA 51:24']),
              dict(label='Amalickiah will not go against Nephihah; keeps to the seashore; garrisons each city', v=['ALMA 51:25']),
              dict(label='“And thus he went on”: Nephihah listed first among cities taken', v=['ALMA 51:26', 'ALMA 51:27']),
              dict(label='The other listed cities later shown in Lamanite hands', v=['ALMA 52:2', 'ALMA 55:7', 'ALMA 55:33', 'ALMA 62:30', 'ALMA 62:32']),
              dict(label='Western Lamanites: “neither durst they cross the head of Sidon, over to the city of Nephihah”', v=['ALMA 56:20', 'ALMA 56:25']),
              dict(label='Nephihah peopled by refugees of Moroni, Lehi, Morianton; Moroni expects it to hold; it falls', v=['ALMA 59:5', 'ALMA 59:9', 'ALMA 59:11']),
              dict(label='Moroni retakes it; Lamanites flee to Moroni “by the seashore”', v=['ALMA 62:14', 'ALMA 62:25', 'ALMA 62:26'])]))

    T.append(dict(
        id='X8', group='Cross-reference', verdict='consistent',
        title="Omer's Route in Ether Matches Mormon's Retreat, Centuries Apart",
        summary='Jaredite and Nephite routes pass the same landmarks in the same order.',
        detail=['Shared places are a rare chance to compare the two histories. Ether could easily have put the hill Shim on the far side of the final hill.',
            'It doesn’t: both accounts reach Shim before the last hill. There still isn’t enough to pin down distances or which side of the neck everything is on.',
            "The two accounts come from different writers about different peoples. Ether 7:5-6 places a king's seat at Moron, “near the land which is called Desolation by the Nephites,” though Ether 9:3 does not say Omer set out from there; Mormon fights at Desolation (Mormon 3:5, 4:19), and both sequences then reach Shim before the final hill.",
            "Mormon 2:16-17 also puts Jashon near Shim during the earlier retreat, and Mormon 2:20 then moves “northward” to Shem. The text does not say on which side of the neck Jashon, Shem, or the hill Shim lies.",
            "Coriantumr's last war points the same way. Ether 14:26 has Shiz chase him “eastward, even to the borders by the seashore,” and the fighting then moves through Corihor and the hill Comnor to the waters of Ripliancum and south to Ogath, with Coriantumr camped by the hill Ramah (Ether 14:27-15:11). Both Jaredite accounts include a seashore reached by going east and the hill that Mormon calls Cumorah, though neither says how far the hill lies from that shore."],
        rows=[dict(label='Moron is near Desolation', v=['ETHER 7:6']),
              dict(label="Omer: many days, past Shim, past the Nephite destruction, east to Ablom", v=['ETHER 9:3']),
              dict(label='Desolation falls; flight to Boaz', v=['MORMON 4:19', 'MORMON 4:20']),
              dict(label='Mormon takes the records from Shim', v=['MORMON 4:23']),
              dict(label='Jordan, then Cumorah', v=['MORMON 5:3', 'MORMON 6:2', 'MORMON 6:4']),
              dict(label="Coriantumr's last war: east to the seashore, then Corihor, Comnor, Ripliancum, and Ogath", v=['ETHER 14:26', 'ETHER 14:27', 'ETHER 14:28', 'ETHER 15:8', 'ETHER 15:10'])]))

    T.append(dict(
        id='X9', group='Cross-reference', verdict='consistent',
        title='The Great Destruction Fits Where the Cities Were',
        summary='The cities destroyed in 3 Nephi meet fates that suit where they were.',
        detail=['The list of ruined cities tests locations we heard about long before. An inland city sinking into the sea would be a problem.',
            'Instead, the city of Moroni, built by the east sea, is the one that sinks into it. The match for Jerusalem is weaker, since the text doesn’t say which Jerusalem it means.',
            "The Moroni match is specific: a city founded on the coast is the one that goes into the sea. The Jerusalem match is weaker, since 3 Nephi 9:7 does not say which Jerusalem it means and many cities in 3 Nephi 9 sink, but it points the same way.",
            "Zarahemla burns rather than sinks (3 Nephi 8:8, 9:3), and it is rebuilt later (4 Nephi 1:8), which also fits."],
        rows=[dict(label='City Moroni founded by the east sea', v=['ALMA 50:13']),
              dict(label='Moroni sinks into the sea', v=['3 NEPHI 8:9', '3 NEPHI 9:4']),
              dict(label='Lamanite Jerusalem joins the borders of Mormon; the waters of Mormon', v=['ALMA 21:1', 'MOSIAH 18:30']),
              dict(label='Jerusalem covered by waters', v=['3 NEPHI 9:7']),
              dict(label='Zarahemla burned, later rebuilt', v=['3 NEPHI 9:3', '4 NEPHI 1:8'])]))

    T.append(dict(
        id='D6', group='Direction', verdict='consistent',
        title='One Meeting, Told Twice, at the Same Spot',
        summary='Two tellings of one meeting put it in the same spot.',
        detail=['This is where the sons of Mosiah’s story rejoins Alma’s. Alma 17 has Alma meet the sons of Mosiah while Alma is heading south from Gideon to Manti, and ten chapters later the sons arrive from the southern wilderness.',
            'For that to work, the road has to be on both routes, and it is. Manti sits near the southern line, and Alma 27 refers back to “the place of which has been spoken.”',
            "For the two accounts to fit, the road between Gideon and Manti must lie on the way from the southern wilderness to Zarahemla. The rest of the text fits that: the strip runs through the borders of Manti by the head of the Sidon (Alma 22:27), and Gideon lies east of Zarahemla across the river (Alma 6:7), with Manti to its south (Alma 17:1).",
            "The writer refers back to the earlier spot without restating it, across a long flashback."],
        rows=[dict(label='Alma journeying southward from Gideon to Manti meets them', v=['ALMA 17:1']),
              dict(label='They reach the southern border; Ammon goes on and meets Alma “over in the place of which has been spoken”', v=['ALMA 27:14', 'ALMA 27:16']),
              dict(label='Alma brings them back to Zarahemla', v=['ALMA 27:20'])]))

    T.append(dict(
        id='M3', group='Naming', verdict='note',
        title='East-Coast Order: Bountiful, Gid, Then Mulek?',
        summary='The preachers’ route seems to skip around, and that order creates no conflict.',
        detail=['The order of Bountiful, Gid, and Mulek affects how we picture the east coast. Mulek seems to be next to Bountiful, yet Nephi and Lehi go from Bountiful to Gid and then Mulek.',
            'Preachers don’t have to travel in map order, and the text never says whether Gid or Mulek is farther north.',
            "Not a contradiction: traveling preachers need not go in map order, and the text never says which of Gid and Mulek is farther north. The test includes it because Alma 51:26 also lists Gid before Mulek. That would fit a list in map order from south to north, but the text does not say the list follows the map."],
        rows=[dict(label='Bountiful, then Gid, then Mulek', v=['HELAMAN 5:14', 'HELAMAN 5:15']),
              dict(label='Mulek is last before Bountiful; “plains between the two cities”', v=['ALMA 51:26', 'ALMA 52:2', 'ALMA 52:20', 'ALMA 52:23', 'ALMA 52:27'])]))

    T.append(dict(
        id='M4', group='Naming', verdict='note',
        title='Is the City of Aaron Far from Ammonihah?',
        summary='The city of Aaron seems a long way from where Alma starts toward it.',
        detail=['Alma sets out for Aaron from Ammonihah, west of the river, but a later verse suggests Aaron is over toward the east.',
            'Maybe it was a long trip, or maybe two places shared the name. Alma turns back quickly, so the text does not let us tell.',
            "Either Alma set out on a long trip across the land, or there are two places called Aaron. The text says nothing about the distance, and Alma turns back “speedily” after the angel appears (8:18), so the test cannot check this. It counts as an open point, not a tension."],
        rows=[dict(label='Alma heads from Ammonihah toward Aaron', v=['ALMA 8:13', 'ALMA 8:18']),
              dict(label='Nephihah between Moroni (east sea) and Aaron', v=['ALMA 50:13', 'ALMA 50:14'])]))

    T.append(dict(
        id='M5', group='Naming', verdict='note',
        title='Mulek “in the Land of Nephi”?',
        summary='One verse puts Mulek “in the land of Nephi,” which is an odd way to say it.',
        detail=['Mulek is a key city on the east coast near Bountiful, while the land of Nephi usually means Lamanite territory far to the south.',
            'The phrase might mean Nephite lands, or Lamanite strongholds in general, or it might be a slip. Either way, every other verse agrees on where Mulek is.',
            "Alma 22:28, 50:8, 50:11, and 54:6 all use “the land of Nephi” for the Lamanite kingdom south of the strip (Alma 22:27). Alma 51:26 and 52:17-27 place Mulek on the east coast near Bountiful, while the city Moroni stands by that line (Alma 50:13).",
            "Readings, none stated in the text: (1) the phrase means the lands of the Nephites, which Mulek was before the Lamanites took it; (2) it means the Lamanite strongholds in general, most of which lay in the land of Nephi; (3) it is a slip."],
        rows=[dict(label='Mulek, “one of the strongest holds of the Lamanites in the land of Nephi”', v=['ALMA 53:6']),
              dict(label='Ammoron leaves the east-coast front “out of the land of Zarahemla”', v=['ALMA 52:12']),
              dict(label='Mulek is the last city before Bountiful', v=['ALMA 52:2', 'ALMA 52:20', 'ALMA 52:23', 'ALMA 52:27']),
              dict(label='The land of Nephi is the Lamanite land south of the strip', v=['ALMA 22:27', 'ALMA 22:28', 'ALMA 50:8', 'ALMA 54:6'])]))
    order = {'Direction': 0, 'Distance': 1, 'Cross-reference': 2, 'Naming': 3}
    T.sort(key=lambda t: (order[t['group']], t['id'][0] != t['group'][0], t['id'][0], int(t['id'][1:])))
    for t in T:
        for r in t.get('rows', []):
            r['label'] = re.sub(r'^“([a-z])', lambda m: '“[' + m.group(1).upper() + ']', r['label'])
    return T
