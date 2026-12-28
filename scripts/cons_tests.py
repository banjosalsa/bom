# Consistency tests for the Internal Consistency and Timeline site.
# Each row cites verses; “kw” lists words that must appear in the cited text (checked by build_consistency.py).
# verdicts: consistent | noteworthy | minor | open | observation
# origin: internal bookkeeping only; never shown on the site.

T = []
def add(**k):
    k.setdefault('detail', []); k.setdefault('calc', [])
    T.append(k)

# ====================================================================== DATES AND CHRONOLOGY
add(id='D1', cat='Dates and Chronology', verdict='consistent', origin='prior',
    title='The Count from Lehi Never Runs Backward',
    summary='Seven writers across seven books give a running total of years since Lehi left Jerusalem. Every total is larger than the one before it.',
    detail=['The totals come from Nephi, Jacob, Enos, Jarom, Omni, Amaron, and Mormon (in his abridgment of Mosiah and 3 Nephi). No writer restates an earlier writer\'s number, so each one had to fit the others without copying.',
            'The Lehi count stops at 609, when the Nephites start counting from the sign of Christ\'s birth instead (3 Nephi 2:8).'],
    calc=['30 < 40 < 55 < 179 < 200 < 238 < 276 < 282 < 320 < 476 < 509 < 600 < 609'],
    rows=[dict(label='30 years', v=['2 NEPHI 5:28'], kw=['thirty years']),
          dict(label='40 years', v=['2 NEPHI 5:34'], kw=['forty years']),
          dict(label='55 years: Nephi gives Jacob the plates', v=['JACOB 1:1'], kw=['fifty and five']),
          dict(label='179 years: Enos grows old', v=['ENOS 1:25'], kw=['seventy and nine']),
          dict(label='200 and 238 years: Jarom', v=['JAROM 1:5', 'JAROM 1:13'], kw=['two hundred']),
          dict(label='276 and 282 years: Omni', v=['OMNI 1:3'], kw=['eighty and two']),
          dict(label='320 years: Amaron', v=['OMNI 1:5'], kw=['three hundred and twenty']),
          dict(label='About 476 years: Mosiah begins to reign', v=['MOSIAH 6:4'], kw=['four hundred and seventy-six']),
          dict(label='509 years: Mosiah dies', v=['MOSIAH 29:46'], kw=['five hundred and nine']),
          dict(label='600 years', v=['3 NEPHI 1:1'], kw=['six hundred years']),
          dict(label='609 years', v=['3 NEPHI 2:6'], kw=['six hundred and nine'])])

add(id='D2', cat='Dates and Chronology', verdict='consistent', origin='prior',
    title='King Mosiah\'s Reign Adds Up Two Ways',
    summary='Mosiah starts to reign at 30, about 476 years after Lehi. He dies in the 33rd year of his reign, at 63, in year 509. Both sums work.',
    detail=['The text treats “the thirtieth year of his age” and “the thirty and third year of his reign” as plain totals, so 30 + 33 = 63 and 476 + 33 = 509. Read the stricter way (“the thirtieth year” as age 29, with 32 years gone by), his age would come out at 61 and the year at 508, so the writer uses one counting habit throughout.',
            'The two verses sit 23 chapters apart.'],
    calc=['476 + 33 = 509', '30 + 33 = 63'],
    rows=[dict(label='Begins to reign at 30, about year 476', v=['MOSIAH 6:4'], kw=['thirtieth year of his age']),
          dict(label='Dies in the 33rd year of his reign, aged 63, year 509', v=['MOSIAH 29:46'], kw=['thirty and third', 'sixty and three'])])

add(id='D3', cat='Dates and Chronology', verdict='consistent', origin='prior',
    title='Ninety-One Judge Years Make Six Hundred',
    summary='The reign of the judges begins as Mosiah dies in year 509. When the 91st year of the judges has passed, 3 Nephi says it is 600 years since Lehi.',
    calc=['509 + 91 = 600'],
    rows=[dict(label='The judges begin; Mosiah dies in year 509', v=['MOSIAH 29:44', 'MOSIAH 29:46'], kw=['reign of the judges', 'five hundred and nine']),
          dict(label='91st year passed = 600 years', v=['3 NEPHI 1:1'], kw=['ninety and first', 'six hundred'])])

add(id='D4', cat='Dates and Chronology', verdict='consistent', origin='new',
    title='Four Calendars Agree at the Switch to Counting from Christ',
    summary='In five verses, 3 Nephi gives the same moment as the 99th year of the judges, 100 years since Mosiah, 609 years since Lehi, and 9 years since the sign. Three of these line up exactly, and the fourth lines up as a running count.',
    detail=['Mosiah died in year 509 (Mosiah 29:46), so 100 years later is 609, matching 3 Nephi 2:6.',
            'The sign came in the 92nd year of the judges (3 Nephi 1:4, 1:26). If the sign year counts as year 1, the 100th judge year is year 9 from the sign, matching 3 Nephi 2:7.',
            '3 Nephi 2:4 lists the years only through the 99th, and the next verse adds “also an hundred years.” 4 Nephi 1:14 does the same thing, moving from the 79th year straight to “an hundred years.” Read that way, all four numbers mark the end of the 100th judge year.'],
    calc=['509 + 100 = 609', 'Judge years 92 through 100 = 9 years from the sign'],
    rows=[dict(label='Sign year: the 92nd year of the judges', v=['3 NEPHI 1:4', '3 NEPHI 1:26'], kw=['ninety and second']),
          dict(label='The 96th through 99th years pass', v=['3 NEPHI 2:4'], kw=['ninety and ninth']),
          dict(label='“An hundred years” since Mosiah', v=['3 NEPHI 2:5'], kw=['hundred years']),
          dict(label='609 years since Lehi', v=['3 NEPHI 2:6'], kw=['six hundred and nine']),
          dict(label='9 years since the sign; the new count begins', v=['3 NEPHI 2:7', '3 NEPHI 2:8'], kw=['nine years', 'reckon']),
          dict(label='The same running-count habit elsewhere', v=['4 NEPHI 1:14'], kw=['seventy and ninth', 'an hundred years', 'in fine'])])

add(id='D5', cat='Dates and Chronology', verdict='consistent', origin='prior',
    title='About Ninety Years of Judge Dates in Strict Order',
    summary='From Alma 1 to 3 Nephi 2, the text marks the judge years more than 160 times. The count never runs backward, apart from flashbacks that the text itself introduces.',
    detail=['Every judge-year date, read in verse order, either stays the same or goes up (see the Timeline tab). The only backward steps are three flashbacks, each introduced as one: the sons of Mosiah\'s 14-year mission (Alma 17:6, placed right after the 14th year closes), a look back at years 1 through 15 (Alma 28:10), and Helaman\'s letter covering years 26 through 29, which Moroni receives in the 30th year (Alma 56:1).',
            'The text never names ten of the years on their own: 3 and 4 (Alma 1:33 runs “until the fifth year”), 12 and 13 (Alma 16:12 covers them as “three years”), 32 through 34 (between Alma 62:39 and 62:52), 55, 59, and 70. Skipping years in a summary is not a contradiction, and no year number is ever reused out of order.'],
    rows=[dict(label='First year of the judges', v=['ALMA 1:1'], kw=['first year']),
          dict(label='Flashback 1: the sons of Mosiah, placed after the 14th year ends', v=['ALMA 16:21', 'ALMA 17:6'], kw=['fourteenth', 'first year of the judges']),
          dict(label='Flashback 2: “from the first year to the fifteenth”', v=['ALMA 28:10'], kw=['fifteenth']),
          dict(label='Flashback 3: Helaman\'s letter, received in the 30th year', v=['ALMA 56:1', 'ALMA 56:9'], kw=['thirtieth', 'twenty and sixth']),
          dict(label='Last judge year before the new count', v=['3 NEPHI 2:4'], kw=['ninety and ninth'])])

add(id='D6', cat='Dates and Chronology', verdict='consistent', origin='prior',
    title='Samuel\'s Five Years and the Unbelievers\' Deadline',
    summary='Samuel prophesies in the 86th year that the sign will come in “five years.” The unbelievers start saying “the time is past” just before the sign comes, early in the 92nd year.',
    calc=['86 + 5 = 91; the sign comes early in year 92'],
    rows=[dict(label='86th year: Samuel preaches', v=['HELAMAN 13:1'], kw=['eighty and sixth']),
          dict(label='“Five years more cometh”', v=['HELAMAN 14:2'], kw=['five years']),
          dict(label='Early in the 92nd year, “the time is past”; the unbelievers set a death deadline', v=['3 NEPHI 1:4', '3 NEPHI 1:5', '3 NEPHI 1:6', '3 NEPHI 1:9'], kw=['ninety and second', 'time is past', 'day set apart']),
          dict(label='The sign comes', v=['3 NEPHI 1:15'], kw=['no darkness'])])

add(id='D7', cat='Dates and Chronology', verdict='consistent', origin='new',
    title='The Sign of Christ\'s Death Falls in Year 34',
    summary='The Nephites count from the sign of the birth. The storm and three days of darkness that Samuel foretold for the death arrive “in the thirty and fourth year, in the first month, on the fourth day,” right after the narrator notes that the 33rd year has passed.',
    detail=['The narrator also says the people were watching for Samuel\'s sign of the death as the 33rd year ended (3 Nephi 8:3), which ties the date to the prophecy in Helaman 14:20.'],
    rows=[dict(label='The count begins at the sign', v=['3 NEPHI 2:8'], kw=['reckon']),
          dict(label='33rd year passed; the people watch for Samuel\'s sign', v=['3 NEPHI 8:2', '3 NEPHI 8:3'], kw=['thirty and third', 'Samuel']),
          dict(label='34th year, first month, fourth day', v=['3 NEPHI 8:5'], kw=['thirty and fourth']),
          dict(label='Samuel\'s sign of the death', v=['HELAMAN 14:20'], kw=['suffer death'])])

add(id='D8', cat='Dates and Chronology', verdict='consistent', origin='prior',
    title='Mormon\'s Age Tracks the Calendar',
    summary='Mormon is about 10 when Ammaron hides the records in year 320, 11 when he moves, 15 when the Lord visits him, and in his 16th year in year 326. All of this puts his birth near year 310, and he is in his seventies at Cumorah in 384.',
    detail=['Ammaron tells him to collect the plates at about age 24, which would be around year 334. Mormon mentions at year 345 that he “had gone” for them (Mormon 2:17). “Had gone” points back to an earlier trip, which fits a pickup some years before.',
            'In year 384 he says he “began to be old” (Mormon 6:6). By the birth estimate he is about 74.'],
    calc=['320 - 10 = about 310', '310 + 16 = 326', '310 + 24 = about 334', '384 - 310 = about 74'],
    rows=[dict(label='Year 320: Ammaron hides the records', v=['4 NEPHI 1:48'], kw=['three hundred and twenty']),
          dict(label='About 10; told to act at about 24', v=['MORMON 1:2', 'MORMON 1:3'], kw=['ten years', 'twenty and four']),
          dict(label='Age 11', v=['MORMON 1:6'], kw=['eleven']),
          dict(label='Age 15', v=['MORMON 1:15'], kw=['fifteen']),
          dict(label='16th year = year 326', v=['MORMON 2:2'], kw=['sixteenth', 'twenty and six']),
          dict(label='“I had gone” for the plates (noted at year 345)', v=['MORMON 2:16', 'MORMON 2:17'], kw=['forty and fifth', 'had gone']),
          dict(label='Year 384: “began to be old”', v=['MORMON 6:5', 'MORMON 6:6'], kw=['eighty and four', 'old'])])

add(id='D9', cat='Dates and Chronology', verdict='consistent', origin='prior',
    title='Mormon\'s Ten-Year Truce',
    summary='The two sides make a treaty in year 350. The Lamanites stay away “ten years more.” Mormon then says the tenth year has passed, “making, in the whole, three hundred and sixty years.”',
    calc=['350 + 10 = 360'],
    rows=[dict(label='Year 350: treaty', v=['MORMON 2:28'], kw=['fiftieth']),
          dict(label='“Ten years more”', v=['MORMON 3:1'], kw=['ten years']),
          dict(label='Year 360', v=['MORMON 3:4'], kw=['three hundred and sixty'])])

add(id='D10', cat='Dates and Chronology', verdict='consistent', origin='new',
    title='Moroni\'s Closing Dates Keep Moving Forward',
    summary='Cumorah comes in 384. Moroni later writes that 400 years have passed, and finally “more than four hundred and twenty years.”',
    calc=['384 < 400 < 420'],
    rows=[dict(label='Year 384', v=['MORMON 6:5'], kw=['eighty and four']),
          dict(label='400 years since the Lord\'s coming', v=['MORMON 8:6'], kw=['four hundred years']),
          dict(label='More than 420 years since the sign', v=['MORONI 10:1'], kw=['four hundred and twenty'])])

add(id='D11', cat='Dates and Chronology', verdict='noteworthy', origin='new',
    title='When Did the Sons of Mosiah Leave?',
    summary='Mosiah tells of their departure before the people choose judges. Alma 17:6 says they left “in the first year of the judges.” Both describe the year of transition, and the 14-year mission matches.',
    detail=['Mosiah 28:9 has them leave, and Mosiah 29:3 notes that “Aaron had gone up” while Mosiah was proposing judges. Mosiah 29:44-46 then puts the founding of the judges and Mosiah\'s death in the same year, 509, so the handover and the departure fall in one year.',
            'Alma 17:4 says they taught 14 years. Their return comes right after “thus ended the fourteenth year” (Alma 16:21).'],
    rows=[dict(label='They depart; Aaron is gone during the debate over judges', v=['MOSIAH 28:9', 'MOSIAH 29:3'], kw=['journey', 'Aaron had gone']),
          dict(label='“In the first year of the judges”', v=['ALMA 17:6'], kw=['first year of the judges']),
          dict(label='Fourteen years; the 14th year ends', v=['ALMA 17:4', 'ALMA 16:21'], kw=['fourteen'])])

add(id='D12', cat='Dates and Chronology', verdict='noteworthy', origin='new',
    title='Was Alma the Elder Too Old to Be “a Young Man”?',
    summary='Potential conflict: Ammon’s arrival is the first datable event after Abinadi’s trial, and Alma’s age puts it roughly 22 years or more after the trial, a span the story never counts. Resolution: the story leaves enough undated time to cover it, so no contradiction follows.',
    detail=['Why Ammon matters: the colony’s story gives no years that tie to the main Nephite count. Ammon’s trip from Zarahemla supplies that tie. He sets out after King Mosiah’s first three years of peace, around year 479 (counting from the time Lehi left Jerusalem), and finds King Limhi, whose father, King Noah, put Abinadi to death.',
            'Potential conflict: Alma is “a young man” at Abinadi’s trial. He dies at 82, around year 509, which puts his birth near 427. If “a young man” means about 30 or younger, the trial happens by about 457. That leaves roughly 22 years or more between the trial and Ammon’s arrival, and the story never mentions a span that long.',
            'Resolution: the story also never says the span is short. It gives no total for these years, only open stretches: Noah’s remaining reign, then Limhi’s two years of peace followed by several wars. These can fill two decades.',
            'Alma’s own story fits the same stretch. His people settle Helam and “multiply and prosper exceedingly.” After Ammon arrives, Limhi’s people escape, and the Lamanite army that loses its way while chasing them finds Helam. As such, Alma’s peaceful years there fall between the trial and that escape.',
            'Verdict: no contradiction, though the reader has to allow for a longer gap than the story suggests at first. The ages and years above are estimates, and the Timeline tab shows these events with dashed bars.'],
    calc=['509 - 82 = about 427 (Alma’s birth)', '427 + 30 = about 457 (latest likely year for the trial)', '479 - 457 = about 22 years from the trial to Ammon’s arrival'],
    rows=[dict(label='Alma is “a young man”', v=['MOSIAH 17:2'], kw=['young man']),
          dict(label='Alma dies at 82; Mosiah dies in year 509', v=['MOSIAH 29:45', 'MOSIAH 29:46'], kw=['eighty and two']),
          dict(label='Benjamin lives 3 years; Ammon goes after 3 years of peace', v=['MOSIAH 6:5', 'MOSIAH 7:1'], kw=['three years']),
          dict(label='Alma\'s people multiply in Helam', v=['MOSIAH 23:19', 'MOSIAH 23:20'], kw=['multiply']),
          dict(label='Limhi\'s two years of peace', v=['MOSIAH 19:29'], kw=['two years']),
          dict(label='The army that chased Limhi finds Alma\'s land', v=['MOSIAH 22:16', 'MOSIAH 23:30', 'MOSIAH 23:35'], kw=['lost'])])

add(id='D13', cat='Dates and Chronology', verdict='noteworthy', origin='new',
    title='Record Keepers Serve Very Long Terms in 4 Nephi',
    summary='The numbers in 4 Nephi imply very long lives. Amos keeps the record 84 years, his son Amos keeps it at least 111 years, and that son\'s brother Ammaron is at least about 125 when he hides the records and speaks to the boy Mormon.',
    detail=['Nephi dies after year 110, and Amos keeps the record 84 years, to year 194. The text states both numbers, and 110 + 84 = 194 checks out exactly.',
            'The second Amos keeps it from 194 until he dies after year 305, which is 111 years. His brother Ammaron takes over and hides the records in 320. Their father died in 194, so Ammaron was born by about 195 and would be about 125 or older in 320.',
            'The text\'s own generation markers fit these long terms. The “first generation from Christ” is gone by 110 (4 Nephi 1:18), and the second is almost all gone by 200 (4 Nephi 1:22), so generations here run about a century. The book never comments on age in this period.',
            'Verdict: internally consistent, but it requires unusually long lives. This is a fact about the text, not a contradiction.'],
    calc=['110 + 84 = 194 (stated)', '305 - 194 = 111 years for the second Amos', '320 - 195 = about 125 for Ammaron'],
    rows=[dict(label='110 years; the first generation passes; Nephi dies; Amos keeps it', v=['4 NEPHI 1:18', '4 NEPHI 1:19'], kw=['hundred and ten', 'Amos']),
          dict(label='Amos keeps it 84 years and dies in year 194', v=['4 NEPHI 1:20', '4 NEPHI 1:21'], kw=['eighty and four', 'ninety and four']),
          dict(label='Year 200: the second generation is almost gone', v=['4 NEPHI 1:22'], kw=['second generation']),
          dict(label='After 305 the second Amos dies; his brother Ammaron takes over', v=['4 NEPHI 1:47'], kw=['three hundred and five', 'brother']),
          dict(label='320: Ammaron hides the records and speaks to Mormon', v=['4 NEPHI 1:48', 'MORMON 1:2'], kw=['twenty', 'Ammaron'])])

add(id='D14', cat='Dates and Chronology', verdict='noteworthy', origin='new',
    title='Small-Plates Writers Span Three Centuries in Few Generations',
    summary='Jacob, born in the wilderness after year 0, hands the plates to his son Enos, who writes “I began to be old” at year 179. Either Jacob fathered Enos late, or both lived long. The handoffs from father to son and brother to brother never conflict with the stated years.',
    detail=['Jacob receives the plates at year 55, and Enos is still writing at 179. If Jacob was born around year 5 and fathered Enos at 60, Enos would be about 114 at year 179. A later birth makes Enos younger but Jacob an older father.',
            'Jarom covers 200 to 238, Omni 238 to 282, and Amaron writes at 320 before handing the plates to his brother Chemish. These are ordinary lengths of time once the handoff from Jacob to Enos is past.'],
    calc=['179 - 55 = 124 years between Jacob receiving the plates and Enos growing old'],
    rows=[dict(label='Jacob, born in the wilderness', v=['1 NEPHI 18:7'], kw=['Jacob']),
          dict(label='Year 55: Jacob receives the plates', v=['JACOB 1:1'], kw=['fifty and five']),
          dict(label='Jacob gives them to his son Enos', v=['JACOB 7:27'], kw=['Enos']),
          dict(label='Year 179: Enos “began to be old”', v=['ENOS 1:25'], kw=['old', 'seventy and nine']),
          dict(label='Jarom, Omni, Amaron, Chemish', v=['JAROM 1:13', 'OMNI 1:3', 'OMNI 1:5', 'OMNI 1:8'], kw=['Chemish'])])

add(id='D15', cat='Dates and Chronology', verdict='consistent', origin='new',
    title='King Benjamin\'s Last Three Years Interlock',
    summary='Benjamin lives three years after crowning Mosiah. Mosiah\'s people have three years without contention, and after “continual peace for the space of three years” Mosiah sends Ammon to find Zeniff\'s people.',
    rows=[dict(label='Benjamin lives three years', v=['MOSIAH 6:5'], kw=['three years']),
          dict(label='No contention for three years', v=['MOSIAH 6:7'], kw=['three years']),
          dict(label='After three years of peace, Mosiah sends Ammon', v=['MOSIAH 7:1', 'MOSIAH 7:2'], kw=['three years', 'sixteen'])])

add(id='D16', cat='Dates and Chronology', verdict='noteworthy', origin='new',
    title='Captain Moroni and His Son Moronihah',
    summary='Moroni is 25 when he takes command in the 18th year, so he was born around year minus 7. He gives the army to his son Moronihah after the 31st year, when Moroni is about 38. The text never gives Moronihah\'s age, but with a father of about 38 he is probably no older than about 20. That is young, though Mormon leads an army even younger.',
    detail=['Mormon leads the Nephite armies in his 16th year (Mormon 2:2), so a commander of about 20 is not out of place. Moroni dies in the 36th year, at about 43.'],
    calc=['18 - 25 = about year -7 (birth)', '31 - (-7) = about 38', '36 - (-7) = about 43 at death'],
    rows=[dict(label='25 years old in the 18th year', v=['ALMA 43:4', 'ALMA 43:17'], kw=['eighteenth', 'twenty and five']),
          dict(label='After the 31st year, command passes to Moronihah', v=['ALMA 62:39', 'ALMA 62:43'], kw=['thirty and first', 'Moronihah']),
          dict(label='Moroni dies in the 36th year', v=['ALMA 63:3'], kw=['Moroni died']),
          dict(label='A younger commander: Mormon, in his 16th year', v=['MORMON 2:2'], kw=['sixteenth'])])

add(id='D17', cat='Dates and Chronology', verdict='noteworthy', origin='new',
    title='When Did Helaman\'s Two Thousand March?',
    summary='Mormon tells of Helaman\'s march with his 2,000 young men just before he closes the 28th year. Helaman\'s own letter dates the march to the 26th year. Both fit if Mormon is stepping back to catch up on the western war, though he never says so.',
    detail=['Alma 53:22 says Helaman “did march at the head of his two thousand stripling soldiers,” and the next verse says “thus ended the twenty and eighth year.” Read alone, that puts the march in the 28th year.',
            'Helaman writes that “in the twenty and sixth year” he marched with them to Judea (Alma 56:9). His letter then carries the same young men through the 27th, 28th, and 29th years, so the earlier date is built into his whole account.',
            'The wording of Alma 53 leaves room for the earlier date. Alma 53:8 turns from Moroni\'s front to the west and says the Lamanites “had gained some ground” there. Alma 53:10 then opens an aside, “I have somewhat to say concerning the people of Ammon,” which goes back to their conversion. The march ends that aside, and verse 22 gives no year of its own.',
            'Verdict: no contradiction, because only the letter dates the march. Mormon does not mark the step back, so a reader who stops at Alma 53 would place it two years late.'],
    calc=['28 - 26 = 2 years between the two placements'],
    rows=[dict(label='Mormon turns to the western war and the people of Ammon', v=['ALMA 53:8', 'ALMA 53:10'], kw=['had gained some ground', 'somewhat to say']),
          dict(label='The march, then the close of the 28th year', v=['ALMA 53:22', 'ALMA 53:23'], kw=['two thousand stripling soldiers', 'twenty and eighth']),
          dict(label='Helaman\'s letter: the march comes in the 26th year', v=['ALMA 56:7', 'ALMA 56:9'], kw=['twenty and sixth year']),
          dict(label='The letter follows the same army through later years', v=['ALMA 56:20', 'ALMA 57:5', 'ALMA 57:6'], kw=['twenty and seventh', 'twenty and eighth', 'twenty and ninth', 'my little band of two thousand'])])

# ====================================================================== NAMES AND LINEAGES
JL = [('Ether','Coriantor','ETHER 1:6','ETHER 11:23','descendant/begat'),('Coriantor','Moron','ETHER 1:7','ETHER 11:18',''),
      ('Moron','Ethem','ETHER 1:8','ETHER 11:14',''),('Ethem','Ahah','ETHER 1:9','ETHER 11:11','list: son; story: descendant'),
      ('Ahah','Seth','ETHER 1:10','ETHER 11:10',''),('Seth','Shiblon','ETHER 1:11','ETHER 11:9','spelled Shiblom in the story'),
      ('Shiblon','Com','ETHER 1:12','ETHER 11:4',''),('Com','Coriantum','ETHER 1:13','ETHER 10:31',''),
      ('Coriantum','Amnigaddah','ETHER 1:14','ETHER 10:31',''),('Amnigaddah','Aaron','ETHER 1:15','ETHER 10:31',''),
      ('Aaron','Heth','ETHER 1:16','ETHER 10:31','list: descendant; story: son'),('Heth','Hearthom','ETHER 1:16','ETHER 10:31',''),
      ('Hearthom','Lib','ETHER 1:17','ETHER 10:29',''),('Lib','Kish','ETHER 1:18','ETHER 10:18',''),('Kish','Corom','ETHER 1:19','ETHER 10:17',''),
      ('Corom','Levi','ETHER 1:20','ETHER 10:16',''),('Levi','Kim','ETHER 1:21','ETHER 10:14',''),('Kim','Morianton','ETHER 1:22','ETHER 10:13',''),
      ('Morianton','Riplakish','ETHER 1:23','ETHER 10:9','descendant in both'),('Riplakish','Shez','ETHER 1:24','ETHER 10:4',''),
      ('Shez','Heth','ETHER 1:25','ETHER 10:1','list: son; story: descendant'),('Heth','Com','ETHER 1:26','ETHER 9:25',''),
      ('Com','Coriantum','ETHER 1:27','ETHER 9:25',''),('Coriantum','Emer','ETHER 1:28','ETHER 9:21',''),('Emer','Omer','ETHER 1:29','ETHER 9:14',''),
      ('Omer','Shule','ETHER 1:30','ETHER 8:1',''),('Shule','Kib','ETHER 1:31','ETHER 7:7',''),('Kib','Orihah','ETHER 1:32','ETHER 7:3',''),
      ('Orihah','Jared','ETHER 1:32','ETHER 6:27','')]
add(id='N1', cat='Names and Lineages', verdict='consistent', origin='prior',
    title='The Jaredite King List Matches the Jaredite Story',
    summary='Ether 1 names 29 links from Ether back to Jared in a single list. Ether 6-11 tells the same line forward as stories. All 29 links match, in the same order, including two men named Com, two named Coriantum, and two named Heth.',
    detail=['Where the list says “son” and the story says “descendant,” or the reverse, the two readings are compatible. Shez is a “son” of Heth in the list, but the story says he was a “descendant” and the only survivor of Heth\'s famine-struck household (Ether 10:1).',
            'The story adds details the list does not need, and they fit it. Kib fathers Shule while in captivity (7:7). Omer is captive half his days (8:4). Coriantum lives to 142 (9:24).',
            'The only mismatch is one of spelling: Shiblon in the list and Shiblom in the story (see “Shiblon or Shiblom?”).'],
    rows=[dict(label=f'{a} ← {b}' + (f' ({n})' if n else ''), v=[x, y], kw=[b]) for a, b, x, y, n in JL])

add(id='N2', cat='Names and Lineages', verdict='minor', origin='prior',
    title='Shiblon or Shiblom?',
    summary='The same Jaredite king is “Shiblon” in Ether\'s king list and “Shiblom” in the story. Different Nephites also carry both spellings: Alma\'s son Shiblon and Mormon\'s commander Shiblom.',
    rows=[dict(label='“Shiblon” in the king list', v=['ETHER 1:11', 'ETHER 1:12'], kw=['Shiblon']),
          dict(label='“Shiblom” in the story', v=['ETHER 11:4', 'ETHER 11:9'], kw=['Shiblom']),
          dict(label='Nephite Shiblon (Alma\'s son) and Nephite Shiblom (a commander)', v=['ALMA 31:7', 'MORMON 6:14'], kw=['Shiblon', 'Shiblom'])])

add(id='N3', cat='Names and Lineages', verdict='consistent', origin='new',
    title='The Record-Keeper Chain Has No Gaps',
    summary='From Nephi to Moroni, the text states or implies every handoff of the records, and each new keeper\'s relationship to the last (son, brother, or appointed successor) matches what other passages say.',
    detail=['The small plates pass from father to son, with three exceptions: Nephi gives them to his brother Jacob, Amaron gives them to his brother Chemish, and Amaleki, who has no children, gives them to King Benjamin.',
            'Alma 50:38 refers back to Alma 37: the chief judge Nephihah refused the records, so Alma gave them to his son Helaman. Alma 63:11 has Shiblon pass them to his nephew Helaman before he dies.',
            'Mormon picks up the plates as Ammaron told him to (Mormon 1:3-4, 2:17), and Moroni finishes his father\'s record (Mormon 8:1).',
            'The only open link is who wrote 4 Nephi (see “Who Wrote 4 Nephi?”).'],
    rows=[dict(label='Nephi → Jacob (brother)', v=['JACOB 1:1'], kw=['Jacob']),
          dict(label='Jacob → Enos (son)', v=['JACOB 7:27'], kw=['Enos']),
          dict(label='Enos → Jarom (son)', v=['JAROM 1:1'], kw=['Enos']),
          dict(label='Jarom → Omni (son)', v=['JAROM 1:15'], kw=['Omni']),
          dict(label='Omni → Amaron → Chemish (brother) → Abinadom (son) → Amaleki (son)', v=['OMNI 1:3', 'OMNI 1:4', 'OMNI 1:8', 'OMNI 1:10', 'OMNI 1:12'], kw=['Chemish', 'Abinadom']),
          dict(label='Amaleki, childless → King Benjamin', v=['OMNI 1:25', 'WORDS OF MORMON 1:10'], kw=['no seed', 'Benjamin']),
          dict(label='Benjamin → Mosiah', v=['MOSIAH 1:16'], kw=['plates']),
          dict(label='Mosiah → Alma the Younger', v=['MOSIAH 28:20'], kw=['Alma']),
          dict(label='Alma → Helaman (son), recalled later', v=['ALMA 37:1', 'ALMA 50:38'], kw=['Helaman']),
          dict(label='Helaman → Shiblon (brother) → Helaman (nephew)', v=['ALMA 63:1', 'ALMA 63:11'], kw=['Shiblon']),
          dict(label='Helaman → his sons (Nephi)', v=['HELAMAN 3:37', 'HELAMAN 16:25'], kw=['Nephi', 'sons']),
          dict(label='Nephi → Nephi (eldest son)', v=['3 NEPHI 1:2', '3 NEPHI 1:3'], kw=['eldest son']),
          dict(label='Nephi (4 Nephi) → Amos (son) → Amos (son) → Ammaron (brother)', v=['4 NEPHI 1:19', '4 NEPHI 1:21', '4 NEPHI 1:47'], kw=['Amos']),
          dict(label='Ammaron → Mormon', v=['MORMON 1:2', 'MORMON 1:4', 'MORMON 2:17'], kw=['Ammaron']),
          dict(label='Mormon → Moroni (son)', v=['MORMON 6:6', 'MORMON 8:1'], kw=['Moroni'])])

add(id='N4', cat='Names and Lineages', verdict='consistent', origin='new',
    title='Same Name, Different People, Never Confused',
    summary='The book reuses many names: four Nephis, three Helamans, two Almas, two Coriantumrs among the Jaredites plus a Nephite one, and three Zorams. Each time, it identifies which one by father, office, or date, and no passage mixes two of them up.',
    detail=['Some reused names belong to people of different eras. Ammon\'s companion Amaleki (Mosiah 7:6) is not the Amaleki who wrote in Omni, whose brother went with Zeniff. Jacob, the robber king (3 Nephi 7:9), is not Nephi\'s brother, and neither is Jacob, the Zoramite commander (Alma 52:20).',
            'The Coriantumr who is Omer\'s son (Ether 8:4) lives generations before the last Jaredite king Coriantumr (Ether 12:1). The text calls the Nephite Coriantumr “a descendant of Zarahemla” (Helaman 1:15).'],
    rows=[dict(label='Nephi, son of Helaman, and his eldest son Nephi', v=['HELAMAN 3:37', '3 NEPHI 1:2'], kw=['Nephi']),
          dict(label='Alma the Elder and Alma “who was the son of Alma”', v=['MOSIAH 17:2', 'MOSIAH 28:20'], kw=['Alma']),
          dict(label='Helaman, “called after the name of his father”', v=['ALMA 63:11'], kw=['called after']),
          dict(label='Three Coriantumrs', v=['ETHER 8:4', 'ETHER 12:1', 'HELAMAN 1:15'], kw=['Coriantumr']),
          dict(label='Three Zorams: Laban\'s servant, a chief captain, the Zoramite leader', v=['1 NEPHI 4:35', 'ALMA 16:5', 'ALMA 31:1'], kw=['Zoram']),
          dict(label='Two Noahs: Zeniff\'s son and a Jaredite rebel', v=['MOSIAH 11:1', 'ETHER 7:14', 'ETHER 7:15'], kw=['Noah']),
          dict(label='Two Amalekis', v=['OMNI 1:12', 'MOSIAH 7:6'], kw=['Amaleki']),
          dict(label='Three Jacobs besides the patriarch Jacob: Nephi\'s brother, the Zoramite who holds Mulek for the Lamanites, and the robber king', v=['1 NEPHI 18:7', 'ALMA 52:20', '3 NEPHI 7:9'], kw=['Jacob', 'Zoramite']),
          dict(label='More Lehis after the patriarch: Zoram\'s son, a commander under Captain Moroni (perhaps the same man), and Helaman\'s son', v=['ALMA 16:5', 'ALMA 43:35', 'HELAMAN 5:4'], kw=['Lehi', 'a man whose name was Lehi']),
          dict(label='Two Moronihahs: Moroni\'s son and a commander at Cumorah', v=['ALMA 62:43', 'MORMON 6:14'], kw=['Moronihah'])])

add(id='N5', cat='Names and Lineages', verdict='consistent', origin='prior',
    title='Ishmael\'s Five Daughters Pair Off Exactly',
    summary='Ishmael has two sons and five daughters (two who rebel and “three other daughters”). Nine chapters later, the five daughters marry Nephi, his three older brothers, and Zoram, who gets “the eldest.”',
    calc=['2 + 3 = 5 daughters; Laman, Lemuel, Sam, Nephi, Zoram = 5 husbands'],
    rows=[dict(label='Two daughters and two sons rebel; three other daughters', v=['1 NEPHI 7:6'], kw=['three other daughters']),
          dict(label='Nephi, his brothers, and Zoram marry the daughters', v=['1 NEPHI 16:7'], kw=['eldest daughter']),
          dict(label='Lehi\'s older sons', v=['1 NEPHI 2:5'], kw=['Laman, Lemuel, and Sam'])])

add(id='N6', cat='Names and Lineages', verdict='consistent', origin='new',
    title='Zoram\'s Line Remembered Five Centuries Later',
    summary='Nephi seizes Laban\'s servant Zoram and makes him swear an oath to come along. About 540 years later, the Lamanite king Ammoron calls himself “a descendant of Zoram, whom your fathers pressed and brought out of Jerusalem,” the same event told from the other side.',
    rows=[dict(label='Nephi seizes Zoram; Zoram swears an oath', v=['1 NEPHI 4:31', '1 NEPHI 4:35'], kw=['seize', 'oath']),
          dict(label='Zoramites named as a group', v=['JACOB 1:13'], kw=['Zoramites']),
          dict(label='Ammoron, “a descendant of Zoram, whom your fathers pressed”', v=['ALMA 54:23'], kw=['pressed'])])

add(id='N7', cat='Names and Lineages', verdict='consistent', origin='new',
    title='Three Passages Tell the Mulek Line',
    summary='Omni says Zarahemla\'s people left Jerusalem when the Babylonians carried King Zedekiah away captive. Helaman names Mulek as the one son of Zedekiah not killed. Ammon and the dissenter Coriantumr are both “a descendant of Zarahemla,” and Zarahemla is a descendant of Mulek.',
    detail=['Lehi\'s story opens in the first year of Zedekiah\'s reign (1 Nephi 1:4), and the 3 Nephi heading says he left that year. Mulek\'s party left when that reign ended, so the two groups left at different times and traveled apart. The book does not say how long Zedekiah reigned.'],
    rows=[dict(label='Lehi\'s story opens in Zedekiah\'s first year', v=['1 NEPHI 1:4'], kw=['Zedekiah']),
          dict(label='Zarahemla\'s people left when Babylon took Zedekiah captive', v=['OMNI 1:15'], kw=['Zedekiah']),
          dict(label='Mulek, the surviving son of Zedekiah', v=['HELAMAN 8:21', 'HELAMAN 6:10'], kw=['Mulek']),
          dict(label='Zarahemla descends from Mulek', v=['MOSIAH 25:2'], kw=['Mulek']),
          dict(label='Ammon and Coriantumr descend from Zarahemla', v=['MOSIAH 7:3', 'HELAMAN 1:15'], kw=['descendant of Zarahemla'])])

add(id='N8', cat='Names and Lineages', verdict='consistent', origin='new',
    title='The Chief Judges in Order',
    summary='The succession of chief judges runs from Alma to the younger Lachoneus over about 120 years, with deaths and replacements dated, and the sequence never conflicts with itself. The text never says when Seezoram took office.',
    detail=['Unknown killers murder Cezoram and his son in the 66th year. Seezoram\'s brother Seantum murders him during Nephi\'s preaching, a few years later. The text names no one between, so Seezoram presumably followed Cezoram\'s son. This is a gap, not a contradiction.'],
    rows=[dict(label='Alma, first chief judge; hands the seat to Nephihah in year 9', v=['MOSIAH 29:42', 'ALMA 4:20'], kw=['Nephihah']),
          dict(label='Nephihah dies; his son Pahoran takes over at the end of year 24', v=['ALMA 50:37', 'ALMA 50:40'], kw=['Pahoran']),
          dict(label='Year 40: Pahoran dies; the people appoint his son Pahoran, and Kishkumen murders him', v=['HELAMAN 1:2', 'HELAMAN 1:5', 'HELAMAN 1:9'], kw=['Pahoran']),
          dict(label='Pacumeni appointed, then killed by Coriantumr', v=['HELAMAN 1:13', 'HELAMAN 1:21'], kw=['Pacumeni']),
          dict(label='Year 42: Helaman, son of Helaman; he dies in year 53, and Nephi follows', v=['HELAMAN 2:2', 'HELAMAN 3:37'], kw=['Helaman']),
          dict(label='Nephi yields the seat to Cezoram', v=['HELAMAN 5:1'], kw=['Cezoram']),
          dict(label='Year 66: Cezoram and his son murdered', v=['HELAMAN 6:15'], kw=['Cezoram']),
          dict(label='Seezoram murdered by his brother', v=['HELAMAN 9:6', 'HELAMAN 9:26'], kw=['Seezoram']),
          dict(label='Lachoneus, then his son Lachoneus', v=['3 NEPHI 1:1', '3 NEPHI 6:19'], kw=['Lachoneus']),
          dict(label='Year 30 after the sign: the chief judge murdered', v=['3 NEPHI 7:1'], kw=['murder the chief judge'])])

add(id='N9', cat='Names and Lineages', verdict='consistent', origin='new',
    title='The Lamanite Royal Line: Amalickiah, Ammoron, Tubaloth',
    summary='Teancum kills Amalickiah, and his brother Ammoron takes the throne. Ammoron dies by Teancum\'s hand in the 31st year. Ten years later, the Lamanite king is “Tubaloth, who was the son of Ammoron.”',
    rows=[dict(label='Ammoron succeeds his brother', v=['ALMA 52:3'], kw=['Ammoron']),
          dict(label='Teancum kills Ammoron', v=['ALMA 62:35', 'ALMA 62:36'], kw=['Ammoron', 'javelin']),
          dict(label='Tubaloth, son of Ammoron, in year 41', v=['HELAMAN 1:14', 'HELAMAN 1:16'], kw=['Tubaloth'])])

add(id='N10', cat='Names and Lineages', verdict='consistent', origin='new',
    title='Lehi Descends from Joseph, Through Manasseh',
    summary='Lehi finds on the brass plates that he descends from Joseph. Five hundred years later, Amulek gives the more specific line: Manasseh, son of Joseph. The two statements agree, and the later one adds detail.',
    rows=[dict(label='“A descendant of Joseph”', v=['1 NEPHI 5:14'], kw=['Joseph']),
          dict(label='“A descendant of Manasseh, who was the son of Joseph”', v=['ALMA 10:3'], kw=['Manasseh'])])

# ====================================================================== STORYLINES AND CROSS-REFERENCES
add(id='S1', cat='Storylines and Cross-References', verdict='noteworthy', origin='prior',
    title='Alma\'s Conversion Told Three Times',
    summary='Mosiah 27 says the priests fasted “two days and two nights” before Alma recovered. Alma himself later says he was helpless “three days and three nights.” The fast is the priests\' vigil, which begins after his companions carry him home, not the whole time he lies helpless.',
    detail=['Mosiah 27:19-22 has Alma carried “helpless” back to his father, who then gathers the priests to fast. The two-day fast begins partway through the three days.'],
    rows=[dict(label='Struck dumb, carried home; the priests gather and fast', v=['MOSIAH 27:19', 'MOSIAH 27:22', 'MOSIAH 27:23'], kw=['two days and two nights']),
          dict(label='Alma: three days and three nights', v=['ALMA 36:10', 'ALMA 36:16'], kw=['three days and three nights']),
          dict(label='Alma to Shiblon: three days and three nights', v=['ALMA 38:8'], kw=['three days and three nights'])])

add(id='S2', cat='Storylines and Cross-References', verdict='noteworthy', origin='prior',
    title='Limhi\'s Explorers and the 24 Plates',
    summary='Limhi tells Ammon about 43 explorers who “found not” Zarahemla but brought back 24 gold plates. The narrator\'s later retelling says they “supposed” the ruined land was Zarahemla. Three passages in three books (Mosiah, Alma, and Ether) give the count as 24.',
    detail=['“Found not” is Limhi speaking after Ammon\'s arrival, when he knew Zarahemla still stood. “Supposed” is what the explorers believed on their return. These describe different moments, not conflicting facts.',
            'The plates are “pure gold” (Mosiah 8:9) and “plates of ore” (Mosiah 21:27). These descriptions are compatible.'],
    rows=[dict(label='43 explorers; “found not” Zarahemla; 24 gold plates', v=['MOSIAH 8:7', 'MOSIAH 8:8', 'MOSIAH 8:9'], kw=['forty and three', 'twenty-four']),
          dict(label='“Having supposed it to be the land of Zarahemla”', v=['MOSIAH 21:25', 'MOSIAH 21:26', 'MOSIAH 21:27'], kw=['supposed']),
          dict(label='Mosiah translates the gold plates', v=['MOSIAH 28:11'], kw=['plates of gold']),
          dict(label='Alma: “those twenty-four plates”', v=['ALMA 37:21'], kw=['twenty-four']),
          dict(label='Moroni: “the twenty and four plates which were found by the people of Limhi”', v=['ETHER 1:2'], kw=['twenty and four'])])

add(id='S3', cat='Storylines and Cross-References', verdict='consistent', origin='new',
    title='Ammon\'s Arrival Seen from Both Sides',
    summary='Mosiah 7 tells Ammon\'s arrival from the explorers\' side. Mosiah 21 retells it from Limhi\'s side, adding why he jailed them: he took them for Noah\'s priests. The tribute of one half that Limhi describes matches the terms the Lamanites set in Mosiah 19.',
    rows=[dict(label='Limhi jails Ammon\'s party for two days', v=['MOSIAH 7:7', 'MOSIAH 7:8'], kw=['prison']),
          dict(label='Limhi took them for Noah\'s priests', v=['MOSIAH 21:23', 'MOSIAH 21:24'], kw=['priests of Noah']),
          dict(label='Limhi: “one half of all we have”', v=['MOSIAH 7:22'], kw=['one half']),
          dict(label='Lamanite terms: “one half of all they possessed”', v=['MOSIAH 19:15'], kw=['one half']),
          dict(label='Limhi\'s summary of Zeniff\'s treaty', v=['MOSIAH 7:21', 'MOSIAH 9:6'], kw=['Shilom'])])

add(id='S4', cat='Storylines and Cross-References', verdict='consistent', origin='new',
    title='One Lamanite Army Ties Two Stories Together',
    summary='When Limhi\'s people escape, the Lamanite army sent after them loses the trail after two days. In the next chapter, partway through Alma\'s story, the same lost army turns up. It first finds Noah\'s runaway priests and then stumbles on Alma\'s city. Both groups reach Zarahemla, Limhi\'s first.',
    rows=[dict(label='The pursuing army gets lost', v=['MOSIAH 22:15', 'MOSIAH 22:16'], kw=['lost']),
          dict(label='The same army, “which had followed after the people of king Limhi”', v=['MOSIAH 23:30', 'MOSIAH 23:31'], kw=['king Limhi']),
          dict(label='Amulon recognizes Alma as a former priest', v=['MOSIAH 24:9'], kw=['Abinadi']),
          dict(label='Limhi reaches Zarahemla; then Alma does', v=['MOSIAH 22:13', 'MOSIAH 24:25'], kw=['Zarahemla'])])

add(id='S5', cat='Storylines and Cross-References', verdict='consistent', origin='new',
    title='The Zeniff Expeditions Told by Two Writers',
    summary='Amaleki, writing on the small plates, says a large group left to reclaim the land of Nephi. Their leader caused a fight that killed all but 50, and the survivors tried again. Zeniff\'s own record, in Mormon\'s abridgment, tells the same two expeditions from inside.',
    detail=['The accounts come from different sets of plates. Amaleki adds that his brother went with them and was never heard from again. Zeniff adds that he was the spy whose call for a treaty set off the fight.'],
    rows=[dict(label='Amaleki: a “stiffnecked” leader, all slain save 50, a second attempt', v=['OMNI 1:27', 'OMNI 1:28', 'OMNI 1:29', 'OMNI 1:30'], kw=['fifty']),
          dict(label='Zeniff: an “austere and a blood-thirsty” ruler, most of the army destroyed, a second attempt', v=['MOSIAH 9:1', 'MOSIAH 9:2', 'MOSIAH 9:3', 'MOSIAH 9:4'], kw=['blood-thirsty'])])

add(id='S6', cat='Storylines and Cross-References', verdict='consistent', origin='new',
    title='The Narrators Keep Every “Hereafter” Promise',
    summary='Eight times the narrators promise to tell something “hereafter.” Each promised account appears later, one of them about 400 years later in the narrative, in Moroni\'s last book.',
    detail=['In 3 Nephi 18:37, Mormon says the multitude did not hear the words Jesus spoke while touching the disciples, and promises to show “hereafter” that the record is true. Moroni 2 gives those words and repeats the detail that “the multitude heard it not, but the disciples heard it.”'],
    rows=[dict(label='Nephi: how he made the plates → 2 Nephi 5', v=['1 NEPHI 19:5', '2 NEPHI 5:30', '2 NEPHI 5:31'], kw=['plates']),
          dict(label='The baptism of Limhi\'s people → Mosiah 25', v=['MOSIAH 21:35', 'MOSIAH 25:17'], kw=['baptize']),
          dict(label='The sons of Mosiah\'s mission → Alma 17', v=['MOSIAH 28:9', 'ALMA 17:1'], kw=['hereafter']),
          dict(label='The Jaredite record → the book of Ether', v=['MOSIAH 28:19', 'ETHER 1:2'], kw=['hereafter']),
          dict(label='The wars of the 18th year → Alma 43', v=['ALMA 35:13', 'ALMA 43:3'], kw=['eighteenth']),
          dict(label='More about Gadianton → Helaman 6', v=['HELAMAN 2:12', 'HELAMAN 6:18'], kw=['Gadianton']),
          dict(label='Christ\'s ministry → 3 Nephi 11', v=['3 NEPHI 10:19', '3 NEPHI 11:1'], kw=['ministry']),
          dict(label='Power to give the Holy Ghost → Moroni 2', v=['3 NEPHI 18:37', 'MORONI 2:2', 'MORONI 2:3'], kw=['multitude heard'])])

add(id='S7', cat='Storylines and Cross-References', verdict='consistent', origin='prior',
    title='The Stripling Warriors\' Numbers Hold',
    summary='Sixty more young men join Helaman\'s 2,000. Later “my two thousand and sixty” have 200 who faint from blood loss, and none die. A separate battle also reports none fallen, and near the end of his letter Helaman says that they have not lost even one.',
    calc=['2,000 + 60 = 2,060'],
    rows=[dict(label='2,000', v=['ALMA 53:22'], kw=['two thousand']),
          dict(label='Plus 60 sons of the Ammonites', v=['ALMA 57:6'], kw=['sixty']),
          dict(label='“My two thousand and sixty”; 200 faint; none perish', v=['ALMA 57:25'], kw=['two thousand and sixty']),
          dict(label='An earlier battle: not one fallen', v=['ALMA 56:56'], kw=['not one soul']),
          dict(label='“Even one soul has not been slain”', v=['ALMA 58:39'], kw=['not been slain'])])

add(id='S8', cat='Storylines and Cross-References', verdict='consistent', origin='prior',
    title='Mormon\'s Twenty-Three Ten-Thousands',
    summary='At Cumorah, Mormon names 13 commanders of ten thousand each, and “ten more,” which makes 23. Only twenty-four are left, counting Mormon and Moroni, and a few others escape south or desert to the Lamanites.',
    calc=['Mormon, Moroni, Gidgiddonah, Lamah, Gilgal, Limhah, Jeneum, Cumenihah, Moronihah, Antionum, Shiblom, Shem, Josh = 13', '13 + 10 = 23'],
    rows=[dict(label='The named commanders', v=['MORMON 6:10', 'MORMON 6:12', 'MORMON 6:13', 'MORMON 6:14'], kw=['ten thousand']),
          dict(label='“Ten more”; 24 left, plus a few who escaped or deserted', v=['MORMON 6:11', 'MORMON 6:15'], kw=['twenty and four', 'ten more'])])

add(id='S9', cat='Storylines and Cross-References', verdict='consistent', origin='new',
    title='Helaman\'s Letter Fits the War Calendar',
    summary='Moroni receives Helaman\'s letter on the second day of the 30th year. The letter covers the 26th through 29th years and ends “this is the twenty and ninth year, in the latter end,” so Helaman wrote it just before it arrived.',
    rows=[dict(label='Received: 30th year, second day of the first month', v=['ALMA 56:1'], kw=['thirtieth']),
          dict(label='Letter covers the 26th, 27th, 28th, and 29th years', v=['ALMA 56:9', 'ALMA 56:20', 'ALMA 57:5', 'ALMA 57:6'], kw=['twenty and']),
          dict(label='Written at the end of the 29th year', v=['ALMA 58:38'], kw=['twenty and ninth year, in the latter end'])])

add(id='S11', cat='Storylines and Cross-References', verdict='consistent', origin='new',
    title='The Two Sets of Plates',
    summary='Nephi says he made a second set of plates for the ministry, “for a wise purpose” he does not know, 30 years after leaving Jerusalem. Later keepers point readers to “the other plates” for wars. Mormon, finding the small plates, uses the same words: “a wise purpose.”',
    rows=[dict(label='Two sets of plates; “a wise purpose ... which purpose I know not”', v=['1 NEPHI 9:3', '1 NEPHI 9:4', '1 NEPHI 9:5'], kw=['wise purpose']),
          dict(label='Nephi made the first plates first, then these by commandment', v=['1 NEPHI 19:1', '1 NEPHI 19:2', '1 NEPHI 19:4'], kw=['other plates']),
          dict(label='Made 30 years after leaving', v=['2 NEPHI 5:28', '2 NEPHI 5:30'], kw=['thirty years', 'Make other plates']),
          dict(label='Later keepers point to the other plates', v=['JAROM 1:14', 'OMNI 1:11'], kw=['plates']),
          dict(label='Mormon: “I do this for a wise purpose”', v=['WORDS OF MORMON 1:3', 'WORDS OF MORMON 1:7'], kw=['wise purpose'])])

add(id='S13', cat='Storylines and Cross-References', verdict='consistent', origin='new',
    title='Alma Remembers His Father\'s Story Correctly',
    summary='Alma\'s summary of his father\'s life, delivered decades after the fact, follows Mosiah 18-24 in order: the church at the waters of Mormon, escape from Noah, Lamanite bondage, and deliverance to Zarahemla.',
    rows=[dict(label='Alma\'s summary', v=['ALMA 5:3', 'ALMA 5:4', 'ALMA 5:5'], kw=['waters of Mormon']),
          dict(label='Waters of Mormon; about 450 people', v=['MOSIAH 18:35'], kw=['four hundred and fifty']),
          dict(label='Fleeing Noah\'s army', v=['MOSIAH 23:1'], kw=['king Noah']),
          dict(label='Delivered to Zarahemla', v=['MOSIAH 24:25'], kw=['Zarahemla'])])

# ====================================================================== PROPHECY AND FULFILLMENT
add(id='P1', cat='Prophecy and Fulfillment', verdict='consistent', origin='prior',
    title='Six Hundred Years from Lehi',
    summary='Lehi and Nephi both say the Messiah comes 600 years after Lehi leaves Jerusalem. The running year count reaches 600 at the end of the 91st judge year, and the sign of the birth comes early in the next year.',
    rows=[dict(label='The 600-year prophecy, three times', v=['1 NEPHI 10:4', '1 NEPHI 19:8', '2 NEPHI 25:19'], kw=['six hundred years']),
          dict(label='600 years; the sign follows', v=['3 NEPHI 1:1', '3 NEPHI 1:13'], kw=['six hundred', 'sign'])])

add(id='P2', cat='Prophecy and Fulfillment', verdict='consistent', origin='new',
    title='Samuel\'s Signs of the Birth',
    summary='Samuel foretells a night with no darkness (“one day and a night and a day”) and a new star. 3 Nephi records both, along with the sun rising “according to its proper order.”',
    rows=[dict(label='No darkness; a day, a night, and a day; a new star', v=['HELAMAN 14:3', 'HELAMAN 14:4', 'HELAMAN 14:5'], kw=['new star']),
          dict(label='Fulfilled', v=['3 NEPHI 1:15', '3 NEPHI 1:19', '3 NEPHI 1:21'], kw=['new star'])])

add(id='P3', cat='Prophecy and Fulfillment', verdict='consistent', origin='new',
    title='Samuel\'s Signs of the Death',
    summary='Samuel foretells hours of thunder and lightning, earthquakes, rocks broken, cities made desolate, and three days of darkness. 3 Nephi 8-10 describes each, including the three days ending.',
    rows=[dict(label='Prophecy', v=['HELAMAN 14:20', 'HELAMAN 14:21', 'HELAMAN 14:24', 'HELAMAN 14:27'], kw=['three days']),
          dict(label='Storm, earthquake, and three hours of upheaval', v=['3 NEPHI 8:5', '3 NEPHI 8:6', '3 NEPHI 8:18', '3 NEPHI 8:19'], kw=['three hours']),
          dict(label='Darkness for three days', v=['3 NEPHI 8:23', '3 NEPHI 10:9'], kw=['three days'])])

add(id='P4', cat='Prophecy and Fulfillment', verdict='consistent', origin='new',
    title='The Record Admits a Missing Fulfillment',
    summary='Samuel also foretold that saints would rise from their graves. The Nephite record left it out. In 3 Nephi 23, Jesus asks why, Nephi remembers that no one wrote it down, and Jesus has it added. The book flags a gap in its own record.',
    rows=[dict(label='“Many graves shall be opened”', v=['HELAMAN 14:25'], kw=['graves']),
          dict(label='“How be it that ye have not written this thing?”', v=['3 NEPHI 23:9', '3 NEPHI 23:11', '3 NEPHI 23:12', '3 NEPHI 23:13'], kw=['not been written'])])

add(id='P5', cat='Prophecy and Fulfillment', verdict='consistent', origin='new',
    title='Abinadi on King Noah and His Priests',
    summary='Abinadi foretells two things: Noah\'s life will be worth no more than “a garment in a hot furnace,” and the priests\' descendants will put believers to death by fire and then become hunted men themselves. Noah\'s own men burn him. In Alma 25, the priests\' descendants burn Lamanite converts, the Lamanites hunt them, and the narrator says Abinadi\'s words are “brought to pass.”',
    detail=['Alma 25:10 quotes Abinadi as saying “What ye shall do unto me shall be a type of things to come.” Mosiah 13:10 has “as a type and a shadow of things which are to come.” The two have the same meaning in different wording, as a narrator recalling a speech would give it.'],
    rows=[dict(label='Noah\'s fate; the priests\' descendants', v=['MOSIAH 12:3', 'MOSIAH 17:15', 'MOSIAH 17:18'], kw=['fire']),
          dict(label='Noah dies by fire', v=['MOSIAH 19:20'], kw=['death by fire']),
          dict(label='The descendants burn believers, and the Lamanites hunt them', v=['ALMA 25:7', 'ALMA 25:8', 'ALMA 25:9', 'ALMA 25:12'], kw=['Abinadi']),
          dict(label='“A type ... of things to come”', v=['MOSIAH 13:10', 'ALMA 25:10'], kw=['type'])])

add(id='P6', cat='Prophecy and Fulfillment', verdict='consistent', origin='new',
    title='Abinadi on Bondage: Struck on the Cheek, Driven Like a Dumb Ass',
    summary='Abinadi says others will strike his people on the cheek, burden them, and drive them “before like a dumb ass.” Under the Lamanites, Limhi\'s people suffer exactly that: their masters strike them on the cheeks, load them with heavy burdens, and drive them “as they would a dumb ass.” The narrator notes that this fulfills “the word of the Lord.”',
    rows=[dict(label='Prophecy', v=['MOSIAH 12:2', 'MOSIAH 12:5'], kw=['cheek', 'dumb ass']),
          dict(label='Fulfillment', v=['MOSIAH 21:3', 'MOSIAH 21:4'], kw=['cheeks', 'dumb ass'])])

add(id='P7', cat='Prophecy and Fulfillment', verdict='consistent', origin='new',
    title='Ammonihah Destroyed in One Day',
    summary='The people of Ammonihah scoff that their great city could not “be destroyed in one day,” and Alma warns that the Lamanites will come when they do not expect it. In the 11th year, “in one day it was left desolate.” Later, Alma 25 mentions the Lamanite side of the same raid in passing.',
    rows=[dict(label='“Destroyed in one day”; Alma\'s warning', v=['ALMA 9:4', 'ALMA 9:18'], kw=['one day', 'Lamanites']),
          dict(label='“In one day it was left desolate”', v=['ALMA 16:9', 'ALMA 16:10'], kw=['one day']),
          dict(label='The Lamanites “destroyed them”', v=['ALMA 25:2'], kw=['Ammonihah'])])

add(id='P8', cat='Prophecy and Fulfillment', verdict='consistent', origin='new',
    title='Nephi Names the Judge\'s Murderer',
    summary='Nephi says the chief judge lies murdered “by his brother.” Runners find the judge dead, and Nephi then names Seantum, “the brother of Seezoram,” as the killer.',
    rows=[dict(label='Prophecy', v=['HELAMAN 8:27'], kw=['brother']),
          dict(label='Found murdered', v=['HELAMAN 9:3', 'HELAMAN 9:6'], kw=['brother']),
          dict(label='Seantum named', v=['HELAMAN 9:26', 'HELAMAN 9:27'], kw=['Seantum'])])

add(id='P9', cat='Prophecy and Fulfillment', verdict='consistent', origin='new',
    title='Coriantumr Lives to See Another People',
    summary='Ether tells Coriantumr he will be the last survivor and will “live to see” another people receive the land. In Omni, the people of Zarahemla find Coriantumr, and he lives with them nine months.',
    rows=[dict(label='Prophecy', v=['ETHER 13:20', 'ETHER 13:21'], kw=['Coriantumr']),
          dict(label='The last battle', v=['ETHER 15:32'], kw=['Coriantumr']),
          dict(label='Found by the people of Zarahemla', v=['OMNI 1:21'], kw=['nine moons'])])

add(id='P10', cat='Prophecy and Fulfillment', verdict='consistent', origin='new',
    title='Four Hundred Years and the Fourth Generation',
    summary='Four prophets, across more than 600 years of narrative, give a single forecast: peace for three generations and many of the fourth, then ruin “in four hundred years.” 4 Nephi marks the generations and Mormon dates the end: destruction in 384, and 400 years have passed by the time Moroni writes.',
    detail=['The generation markers in 4 Nephi (first generation gone by 110, second by 200) put the fourth generation in the 300s, which is when the Nephite collapse comes.'],
    rows=[dict(label='Nephi: three generations, many of the fourth', v=['1 NEPHI 12:11', '1 NEPHI 12:12', '2 NEPHI 26:9'], kw=['fourth generation']),
          dict(label='Alma: 400 years from Christ\'s appearance', v=['ALMA 45:10', 'ALMA 45:12'], kw=['four hundred years']),
          dict(label='Samuel: 400 years; the fourth generation', v=['HELAMAN 13:5', 'HELAMAN 13:9', 'HELAMAN 13:10'], kw=['four hundred years']),
          dict(label='Jesus: “the fourth generation”', v=['3 NEPHI 27:32'], kw=['fourth generation']),
          dict(label='Generation markers', v=['4 NEPHI 1:18', '4 NEPHI 1:22'], kw=['generation']),
          dict(label='384; then “four hundred years have passed away”', v=['MORMON 6:5', 'MORMON 8:2', 'MORMON 8:6'], kw=['four hundred'])])

add(id='P11', cat='Prophecy and Fulfillment', verdict='consistent', origin='new',
    title='Twelve Disciples, and the Holy Ghost Falls on Them',
    summary='Nephi sees “twelve others” chosen, and the Holy Ghost falls on them. In 3 Nephi, Jesus chooses twelve, the narrator names all twelve, and the Holy Ghost falls on them.',
    rows=[dict(label='Nephi\'s vision', v=['1 NEPHI 12:7', '1 NEPHI 12:8'], kw=['twelve']),
          dict(label='The twelve named', v=['3 NEPHI 19:4'], kw=['Nephi']),
          dict(label='The Holy Ghost falls on them', v=['3 NEPHI 19:13'], kw=['Holy Ghost'])])

add(id='P12', cat='Prophecy and Fulfillment', verdict='consistent', origin='new',
    title='Nine Disciples Depart; Three Remain',
    summary='Jesus tells nine disciples they will come to him after age 72 and tells three they will never die. By year 100, the disciples have “all gone to the paradise of God, save it were the three.” Three centuries later, Moroni says that he and his father, Mormon, have seen the three.',
    rows=[dict(label='Seventy-two years; three who never die', v=['3 NEPHI 28:3', '3 NEPHI 28:7'], kw=['seventy and two', 'never taste of death']),
          dict(label='All gone save the three', v=['4 NEPHI 1:14'], kw=['save it were the three']),
          dict(label='“My father and I have seen them”', v=['MORMON 8:10', 'MORMON 8:11'], kw=['seen them'])])

# ====================================================================== ORIGINAL HEADINGS
add(id='H1', cat='Original Headings', verdict='consistent', origin='new',
    title='The 1 Nephi Heading Matches the Book',
    summary='The opening heading names Lehi\'s four sons “beginning at the eldest”: Laman, Lemuel, Sam, and Nephi. It also mentions the three-day journey, marriage to Ishmael\'s daughters, the place called Bountiful, and the crossing. Each claim matches the body text, including the birth order.',
    heading=['1 NEPHI', None],
    rows=[dict(label='“My elder brothers, who were Laman, Lemuel, and Sam”; three days', v=['1 NEPHI 2:5', '1 NEPHI 2:6'], kw=['Laman, Lemuel, and Sam', 'three days']),
          dict(label='“Sam, mine elder brother”', v=['2 NEPHI 5:6'], kw=['elder brother']),
          dict(label='They marry the daughters of Ishmael', v=['1 NEPHI 16:7'], kw=['to wife']),
          dict(label='Bountiful; the large waters', v=['1 NEPHI 17:5'], kw=['Bountiful'])])

add(id='H2', cat='Original Headings', verdict='consistent', origin='new',
    title='The 2 Nephi and Jacob Headings Match',
    summary='The 2 Nephi heading lists, in order, Lehi\'s death, the brothers\' rebellion, and the warning to flee. The Jacob heading promises a man “who seeketh to overthrow the doctrine of Christ.” The body text says Sherem preached “that he might overthrow the doctrine of Christ.”',
    heading=['2 NEPHI', None],
    rows=[dict(label='Lehi dies; the brothers grow angry; the Lord warns Nephi', v=['2 NEPHI 4:12', '2 NEPHI 4:13', '2 NEPHI 5:5'], kw=['died', 'depart']),
          dict(label='Sherem, “that he might overthrow the doctrine of Christ”', v=['JACOB 7:1', 'JACOB 7:2'], kw=['overthrow the doctrine of Christ'])])

add(id='H3', cat='Original Headings', verdict='consistent', origin='new',
    title='The Zeniff and Alma Headings Mark Exact Section Breaks',
    summary='The heading before Mosiah 9 says Zeniff\'s record runs “until the time that they were delivered out of the hands of the Lamanites.” That deliverance happens at the end of Mosiah 22, and the next heading, “An account of Alma,” starts Mosiah 23. Likewise, Alma 44 ends “thus ended the record of Alma,” and the next heading starts “the record of Helaman.”',
    heading=['MOSIAH', 9],
    rows=[dict(label='Limhi\'s people reach Zarahemla: the end of Zeniff\'s record', v=['MOSIAH 22:13', 'MOSIAH 22:14'], kw=['Zarahemla']),
          dict(label='Mosiah 23 begins with Alma', v=['MOSIAH 23:1'], kw=['Alma']),
          dict(label='“Thus ended the record of Alma” (the Alma 45 heading follows)', v=['ALMA 44:24'], kw=['record of Alma'])])

add(id='H4', cat='Original Headings', verdict='consistent', origin='new',
    title='The Headings Inside Alma Name the Right People',
    summary='The headings for Alma 17, 21, 36, 38, and 39 name the sons of Mosiah, “Aaron, and Muloki,” and Alma\'s three sons in order: Helaman, Shiblon, and Corianton. Each name and relationship matches the body text.',
    heading=['ALMA', 21],
    rows=[dict(label='The sons “rejected their rights to the kingdom”', v=['ALMA 17:6', 'MOSIAH 29:3'], kw=['kingdom']),
          dict(label='Aaron and Muloki', v=['ALMA 20:2', 'ALMA 21:11'], kw=['Muloki']),
          dict(label='Helaman the eldest; Shiblon and Corianton', v=['ALMA 31:7', 'ALMA 39:1'], kw=['Shiblon'])])

add(id='H5', cat='Original Headings', verdict='consistent', origin='new',
    title='The Helaman Headings Match',
    summary='The Helaman heading promises the records of Helaman “and also ... of his sons, even down to the coming of Christ,” and Lamanite conversions. The heading at Helaman 7 mentions pestilence, repentance, and Samuel. Each item appears in the text.',
    heading=['HELAMAN', 7],
    rows=[dict(label='Helaman dies; his son Nephi follows; the book ends “according to the record of Helaman and his sons”', v=['HELAMAN 3:37', 'HELAMAN 16:25'], kw=['Nephi', 'his sons']),
          dict(label='The Lamanites converted', v=['HELAMAN 5:50'], kw=['Lamanites']),
          dict(label='Famine and pestilence', v=['HELAMAN 11:5', 'HELAMAN 11:15'], kw=['famine']),
          dict(label='Samuel the Lamanite', v=['HELAMAN 13:2'], kw=['Samuel'])])

add(id='H6', cat='Original Headings', verdict='consistent', origin='new',
    title='The 3 Nephi Heading\'s Five-Generation Lineage',
    summary='The heading traces Nephi\'s line through Helaman, Helaman, Alma, and Alma, back to Nephi son of Lehi, who left “in the first year of the reign of Zedekiah.” The body text confirms every link, scattered across five books.',
    heading=['3 NEPHI', None],
    rows=[dict(label='Lehi left in Zedekiah\'s first year', v=['1 NEPHI 1:4'], kw=['first year of the reign of Zedekiah']),
          dict(label='Alma the Elder, “a descendant of Nephi”', v=['MOSIAH 17:2'], kw=['descendant of Nephi']),
          dict(label='Alma, “the son of Alma”', v=['MOSIAH 28:20'], kw=['son of Alma']),
          dict(label='Helaman, son of Alma; Helaman, son of Helaman', v=['ALMA 31:7', 'ALMA 63:11'], kw=['Helaman']),
          dict(label='Nephi, son of Helaman, and his son Nephi', v=['HELAMAN 3:37', '3 NEPHI 1:2'], kw=['son'])])

add(id='H7', cat='Original Headings', verdict='consistent', origin='new',
    title='The 3 Nephi 11 and Moroni 9 Headings Match',
    summary='The 3 Nephi 11 heading puts Christ\'s appearance at Bountiful, and the chapter opens at “the temple which was in the land Bountiful.” The Moroni 9 heading calls the chapter “the second epistle of Mormon,” and the first epistle is Moroni 8.',
    heading=['3 NEPHI', 11],
    rows=[dict(label='Bountiful', v=['3 NEPHI 11:1'], kw=['Bountiful']),
          dict(label='The first epistle is Moroni 8', v=['MORONI 8:1'], kw=['epistle'])])

add(id='H8', cat='Original Headings', verdict='consistent', origin='prior',
    title='Who Wrote 4 Nephi?',
    summary='The 1830 heading reads “The Book of Nephi, which is the son of Nephi, one of the disciples of Jesus Christ.” If the author is the disciple\'s son, every date works. If he is the disciple himself, the book conflicts with the nine disciples departing after age 72, with all the disciples but three gone by year 100, and it requires a lifespan of about 130 years, if he was about 20 when he took over the records.',
    detail=['The Joseph Smith Papers transcript of the 1830 edition gives the wording above. The modern wording (“Who Is the Son of Nephi—One of the Disciples of Jesus Christ”) has the same ambiguity.',
            '3 Nephi 19:4 lists among the twelve “his son, whose name was Jonas,” right after the disciple Nephi and his brother Timothy. If “his” means Nephi, the disciple already had a son old enough to be a disciple in the year of Christ\'s visit. The disciple also takes over the records around the year of the sign (3 Nephi 1:2-3). If he was about 20 then, he would be about 130 in year 110, when the author of 4 Nephi dies. The son reading avoids this.',
            '4 Nephi 1:19 calls the author “Nephi, he that kept this last record,” and says he died. That also rules out reading him as one of the three who never die.'],
    heading=['4 NEPHI', None],
    rows=[dict(label='The disciple Nephi receives the records', v=['3 NEPHI 1:2', '3 NEPHI 1:3'], kw=['eldest son']),
          dict(label='Nephi, his brother Timothy, and “his son ... Jonas”', v=['3 NEPHI 19:4'], kw=['Jonas']),
          dict(label='Nine depart after 72; three never die', v=['3 NEPHI 28:3', '3 NEPHI 28:7'], kw=['seventy and two']),
          dict(label='All gone save three by year 100', v=['4 NEPHI 1:14'], kw=['three who should tarry']),
          dict(label='Nephi “that kept this last record” dies after 110', v=['4 NEPHI 1:18', '4 NEPHI 1:19'], kw=['died'])])

add(id='H9', cat='Original Headings', verdict='observation', origin='prior',
    title='The Title Page\'s “By the Hand of Mormon”',
    summary='The title page describes the book as an account “by the hand of Mormon,” sealed by Moroni, with an abridgment of Ether. The sealing and the Ether abridgment match the text, but large parts are not Mormon\'s: Mormon inserts the small plates whole, and Moroni writes the last books.',
    detail=['This is a mismatch in how the book describes itself, not a contradiction in its story. Words of Mormon explains the insertion.'],
    rows=[dict(label='Mormon adds the small plates', v=['WORDS OF MORMON 1:3', 'WORDS OF MORMON 1:5'], kw=['plates']),
          dict(label='Moroni abridges Ether', v=['ETHER 1:1', 'ETHER 1:2'], kw=['Moroni']),
          dict(label='Moroni seals the records', v=['MORONI 10:2'], kw=['seal'])])

add(id='X1', cat='Text Observations', verdict='observation', origin='prior',
    title='A Missing Word in Helaman 3:3',
    summary='The verse reads “the forty and sixth, yea,” with no “year.” This is a slip in the wording, not in the story: Helaman 3:18 then closes the 46th year as expected.',
    rows=[dict(label='“The forty and sixth, yea”', v=['HELAMAN 3:3'], kw=['forty and sixth']),
          dict(label='“The forty and sixth year of the reign of the judges ended”', v=['HELAMAN 3:18'], kw=['forty and sixth year'])])
