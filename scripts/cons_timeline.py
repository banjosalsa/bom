# Timeline events. Years are counted from Lehi's departure (year 0).
# J(n) converts a judge year, C(n) a year from the sign of Christ's birth (see test D3 and D4).
# approx=True marks a placement the text does not date; the note says what it rests on.
def J(n): return 509 + n
def C(n): return 600 + n

ERAS = [
    dict(id='lehi', name='Lehi to Benjamin', start=-5, end=480, note='Dated by the running count from Lehi on the small plates.'),
    dict(id='zeniff', name='The Zeniff Colony', start=395, end=515, note='Mostly undated. Bars are approximate, placed from Alma the Elder\'s age (see “Alma the Elder\'s Age Fixes the Zeniff Colony\'s Timeline”).'),
    dict(id='judges', name='Reign of the Judges', start=505, end=605, note='Dated year by year in Alma and Helaman.'),
    dict(id='christ', name='Christ to Ammaron', start=595, end=925, note='Dated from the sign of Christ\'s birth.'),
    dict(id='mormon', name='Mormon and Moroni', start=905, end=1025, note='Dated by Mormon\'s year counts and his age.'),
]

E = []
def ev(y, label, v, era, kind, end=None, approx=False, note=None, lane=None):
    E.append(dict(y=y, end=end, label=label, v=v, era=era, kind=kind, approx=approx, note=note, lane=lane))

# ---------------- Lehi to Benjamin
ev(0, 'Lehi leaves Jerusalem in the first year of Zedekiah', ['1 NEPHI 1:4', '1 NEPHI 2:4'], 'lehi', 'migration', note='The story opens in that year, and the 3 Nephi heading says Lehi left in that year.')
ev(0, 'Eight years in the wilderness', ['1 NEPHI 17:4'], 'lehi', 'migration', end=8)
ev(9, 'Ship built at Bountiful; crossing to the promised land', ['1 NEPHI 17:5', '1 NEPHI 18:23'], 'lehi', 'migration', approx=True, note='Placed just after the eight years.')
ev(20, 'Lehi dies; Nephi separates from his brothers', ['2 NEPHI 4:12', '2 NEPHI 5:5'], 'lehi', 'ruler', approx=True, note='Undated. It falls between the landing and the 30-year mark.')
ev(30, 'Nephi makes the small plates', ['2 NEPHI 5:28', '2 NEPHI 5:30'], 'lehi', 'record')
ev(40, 'Forty years: wars with the Lamanites', ['2 NEPHI 5:34'], 'lehi', 'war')
ev(55, 'Nephi gives Jacob the plates', ['JACOB 1:1'], 'lehi', 'record')
ev(179, 'Enos grows old', ['ENOS 1:25'], 'lehi', 'record')
ev(200, 'Jarom: 200 years', ['JAROM 1:5'], 'lehi', 'record')
ev(238, 'Jarom gives the plates to Omni', ['JAROM 1:13', 'JAROM 1:15'], 'lehi', 'record')
ev(282, 'Omni gives the plates to Amaron', ['OMNI 1:3'], 'lehi', 'record')
ev(320, 'Amaron: the wicked part destroyed; plates to Chemish', ['OMNI 1:5', 'OMNI 1:8'], 'lehi', 'record')
ev(340, 'Mosiah I flees to Zarahemla and finds the Mulekites', ['OMNI 1:12', 'OMNI 1:14'], 'lehi', 'migration', approx=True, note='Undated. It falls after 320 and before Benjamin.')
ev(350, 'Coriantumr\'s stone interpreted', ['OMNI 1:20', 'OMNI 1:21'], 'lehi', 'record', approx=True, note='In the days of Mosiah I.')
ev(412, 'Benjamin\'s wars; Amaleki gives Benjamin the plates', ['OMNI 1:24', 'OMNI 1:25', 'OMNI 1:30'], 'lehi', 'war', approx=True, note='During Benjamin\'s reign, before 476. Amaleki finishes his record after Zeniff\'s group has left.')
ev(476, 'Mosiah begins to reign at 30', ['MOSIAH 6:4'], 'lehi', 'ruler')
ev(479, 'Benjamin dies; Ammon\'s party sets out', ['MOSIAH 6:5', 'MOSIAH 7:1'], 'lehi', 'ruler')

# ---------------- Zeniff colony (approximate, see D12)
ev(409, 'Zeniff\'s first expedition fails; second sets out', ['OMNI 1:28', 'OMNI 1:29', 'MOSIAH 9:2', 'MOSIAH 9:3'], 'zeniff', 'migration', approx=True, note='Undated. It must fall early enough for Zeniff\'s reign of about 35 years.')
ev(410, 'Zeniff reigns (about 35 years)', ['MOSIAH 9:14', 'MOSIAH 10:5', 'MOSIAH 10:22'], 'zeniff', 'ruler', end=445, approx=True, note='A war comes in his 13th year, and 22 years of “continual peace” follow it.', lane=0)
ev(427, 'Alma the Elder born (computed)', ['MOSIAH 29:45'], 'zeniff', 'ruler', approx=True, note='Computed: he dies at 82 around year 509.')
ev(445, 'Noah reigns', ['MOSIAH 11:1'], 'zeniff', 'ruler', end=456, approx=True, lane=0)
ev(453, 'Abinadi\'s first warning, then two years later his return', ['MOSIAH 11:20', 'MOSIAH 12:1'], 'zeniff', 'prophecy', approx=True)
ev(455, 'Abinadi burned; the young Alma flees', ['MOSIAH 17:2', 'MOSIAH 17:4', 'MOSIAH 17:20'], 'zeniff', 'prophecy', approx=True, note='An estimate that keeps Alma (born about 427) under 30, still “a young man.”')
ev(456, 'Noah burned; Limhi reigns under tribute', ['MOSIAH 19:20', 'MOSIAH 19:26'], 'zeniff', 'ruler', end=479, approx=True, lane=0)
ev(456, 'Alma\'s people in Helam, then in bondage to Amulon', ['MOSIAH 23:19', 'MOSIAH 24:9'], 'zeniff', 'migration', end=480, approx=True, lane=1)
ev(479, 'Ammon reaches Limhi (fixed by Mosiah 7:1)', ['MOSIAH 7:7', 'MOSIAH 21:22'], 'zeniff', 'migration')
ev(480, 'Limhi escapes; the pursuing army finds Helam', ['MOSIAH 22:11', 'MOSIAH 23:30', 'MOSIAH 23:35'], 'zeniff', 'migration', approx=True)
ev(481, 'Alma reaches Zarahemla; Limhi\'s people baptized', ['MOSIAH 24:25', 'MOSIAH 25:17', 'MOSIAH 25:18'], 'zeniff', 'migration', approx=True)
ev(509, 'Alma the Elder dies at 82', ['MOSIAH 29:45', 'MOSIAH 29:46'], 'zeniff', 'ruler', approx=True, note='The text tells his death beside Mosiah\'s, which it dates to year 509.')

# ---------------- Reign of the judges
ev(J(0), 'Mosiah dies; the reign of the judges begins', ['MOSIAH 29:44', 'MOSIAH 29:46'], 'judges', 'ruler')
ev(J(1), 'Nehor; the sons of Mosiah leave', ['ALMA 1:2', 'ALMA 17:6'], 'judges', 'record')
ev(J(5), 'Amlici\'s rebellion', ['ALMA 2:1'], 'judges', 'war')
ev(J(9), 'Alma gives the judgment seat to Nephihah', ['ALMA 4:20'], 'judges', 'ruler')
ev(J(10), 'Alma and Amulek in Ammonihah', ['ALMA 8:3', 'ALMA 14:23'], 'judges', 'prophecy')
ev(J(11), 'Ammonihah destroyed in one day', ['ALMA 16:1', 'ALMA 16:10'], 'judges', 'war')
ev(J(14), 'The sons of Mosiah return after 14 years', ['ALMA 16:21', 'ALMA 17:1', 'ALMA 17:4'], 'judges', 'migration', approx=True, note='The text tells their return right after the 14th year ends.')
ev(J(17), 'Korihor; mission to the Zoramites', ['ALMA 30:6', 'ALMA 31:7'], 'judges', 'prophecy')
ev(J(18), 'Moroni, aged 25, becomes chief captain', ['ALMA 43:4', 'ALMA 43:17'], 'judges', 'war')
ev(J(19), 'Alma departs and is never heard of again', ['ALMA 45:2', 'ALMA 45:18'], 'judges', 'record')
ev(J(24), 'Nephihah dies; Pahoran chief judge', ['ALMA 50:37', 'ALMA 50:40'], 'judges', 'ruler')
ev(J(25), 'Amalickiah\'s campaign; Teancum kills him', ['ALMA 51:26', 'ALMA 51:34', 'ALMA 51:37'], 'judges', 'war')
ev(J(26), 'Helaman marches with the 2,000', ['ALMA 56:9', 'ALMA 53:22'], 'judges', 'war', note='Dated by Helaman\'s letter. Alma 53 tells the march just before the 28th year ends.')
ev(J(29), 'Helaman writes his letter', ['ALMA 58:38'], 'judges', 'war')
ev(J(30), 'Letter received; Nephihah lost', ['ALMA 56:1', 'ALMA 59:11'], 'judges', 'war')
ev(J(31), 'Nephihah retaken; Teancum and Ammoron die', ['ALMA 62:26', 'ALMA 62:35', 'ALMA 62:36'], 'judges', 'war')
ev(J(35), 'Helaman dies', ['ALMA 62:52'], 'judges', 'record')
ev(J(36), 'Moroni dies', ['ALMA 63:3'], 'judges', 'war')
ev(J(37), 'Hagoth\'s ships sail north', ['ALMA 63:5', 'ALMA 63:6'], 'judges', 'migration')
ev(J(39), 'Shiblon dies; records to Helaman', ['ALMA 63:10', 'ALMA 63:11'], 'judges', 'record')
ev(J(40), 'Pahoran dies; his sons contend; Kishkumen', ['HELAMAN 1:2', 'HELAMAN 1:9'], 'judges', 'ruler')
ev(J(41), 'Coriantumr takes Zarahemla', ['HELAMAN 1:14', 'HELAMAN 1:20', 'HELAMAN 1:21'], 'judges', 'war')
ev(J(42), 'Helaman, son of Helaman, chief judge', ['HELAMAN 2:1', 'HELAMAN 2:2'], 'judges', 'ruler')
ev(J(53), 'Helaman dies; Nephi chief judge', ['HELAMAN 3:37'], 'judges', 'ruler')
ev(J(58), 'Zarahemla lost to dissenters and Lamanites', ['HELAMAN 4:5'], 'judges', 'war')
ev(J(62), 'Nephi yields the seat to Cezoram', ['HELAMAN 4:18', 'HELAMAN 5:1'], 'judges', 'ruler')
ev(J(66), 'Cezoram and his son murdered', ['HELAMAN 6:15'], 'judges', 'ruler')
ev(J(69), 'Nephi returns; Seezoram murdered', ['HELAMAN 7:1', 'HELAMAN 9:6'], 'judges', 'prophecy', approx=True, note='The murder happens during Nephi\'s preaching after year 69.')
ev(J(72), 'War, then famine (years 72 to 76)', ['HELAMAN 11:1', 'HELAMAN 11:5', 'HELAMAN 11:17'], 'judges', 'war', end=J(76))
ev(J(86), 'Samuel the Lamanite: “five years more”', ['HELAMAN 13:1', 'HELAMAN 14:2'], 'judges', 'prophecy')
ev(J(90), 'Great signs and wonders', ['HELAMAN 16:13'], 'judges', 'prophecy')
ev(J(91), '600 years from Lehi', ['3 NEPHI 1:1'], 'judges', 'record')
ev(J(92), 'The sign of Christ\'s birth', ['3 NEPHI 1:4', '3 NEPHI 1:15'], 'judges', 'prophecy')

# ---------------- Christ to Ammaron
ev(C(9), 'The new count from the sign; 609 from Lehi', ['3 NEPHI 2:6', '3 NEPHI 2:8'], 'christ', 'record')
ev(C(13), 'War with the Gadianton robbers', ['3 NEPHI 2:11'], 'christ', 'war')
ev(C(16), 'Giddianhi\'s letter to Lachoneus', ['3 NEPHI 3:1'], 'christ', 'war')
ev(C(19), 'Giddianhi killed', ['3 NEPHI 4:5', '3 NEPHI 4:14'], 'christ', 'war')
ev(C(26), 'The Nephites return to their lands', ['3 NEPHI 6:1'], 'christ', 'migration')
ev(C(30), 'The chief judge murdered; tribes form', ['3 NEPHI 7:1', '3 NEPHI 7:14'], 'christ', 'ruler')
ev(C(34), 'The storm and three days of darkness', ['3 NEPHI 8:5', '3 NEPHI 10:9'], 'christ', 'prophecy')
ev(C(34), 'Christ appears at Bountiful', ['3 NEPHI 10:18', '3 NEPHI 11:1'], 'christ', 'prophecy')
ev(C(36), 'All converted; peace', ['4 NEPHI 1:2'], 'christ', 'record')
ev(C(100), 'The disciples all gone except the three', ['4 NEPHI 1:14'], 'christ', 'prophecy')
ev(C(110), 'The first generation gone; Nephi dies; Amos keeps the record', ['4 NEPHI 1:18', '4 NEPHI 1:19'], 'christ', 'record')
ev(C(194), 'Amos dies; his son Amos keeps the record', ['4 NEPHI 1:21'], 'christ', 'record')
ev(C(200), 'The second generation nearly gone', ['4 NEPHI 1:22'], 'christ', 'record')
ev(C(201), 'Pride; the people stop sharing property', ['4 NEPHI 1:24', '4 NEPHI 1:25'], 'christ', 'record')
ev(C(231), 'A great division among the people', ['4 NEPHI 1:35'], 'christ', 'war')
ev(C(305), 'Amos dies; his brother Ammaron keeps the record', ['4 NEPHI 1:47'], 'christ', 'record')
ev(C(320), 'Ammaron hides the records', ['4 NEPHI 1:48'], 'christ', 'record')

# ---------------- Mormon and Moroni
ev(C(310), 'Mormon born (computed)', ['MORMON 1:2'], 'mormon', 'record', approx=True, note='About 10 in year 320.')
ev(C(320), 'Ammaron speaks to the 10-year-old Mormon', ['MORMON 1:2', 'MORMON 1:3'], 'mormon', 'record')
ev(C(321), 'Mormon, 11, carried to Zarahemla', ['MORMON 1:6'], 'mormon', 'migration', approx=True)
ev(C(326), 'Mormon leads the Nephite army in his 16th year', ['MORMON 2:2'], 'mormon', 'war')
ev(C(334), 'Mormon takes the plates at about 24', ['MORMON 1:3', 'MORMON 2:17'], 'mormon', 'record', approx=True, note='Ammaron said “about twenty and four years old.”')
ev(C(345), 'The Nephites flee', ['MORMON 2:16'], 'mormon', 'war')
ev(C(350), 'Treaty dividing the land', ['MORMON 2:28'], 'mormon', 'war')
ev(C(360), 'The Lamanite king\'s letter', ['MORMON 3:4'], 'mormon', 'war')
ev(C(362), 'Mormon refuses to lead; the Nephites attack the next year', ['MORMON 3:8', 'MORMON 3:11', 'MORMON 4:1'], 'mormon', 'war', end=C(363))
ev(C(375), 'The Lamanites return in force', ['MORMON 4:16'], 'mormon', 'war')
ev(C(377), 'Mormon leads again', ['MORMON 4:16', 'MORMON 5:1', 'MORMON 5:5'], 'mormon', 'war', approx=True, note='After the Lamanites return in year 375 and before year 379 ends.')
ev(C(384), 'Cumorah', ['MORMON 6:5', 'MORMON 6:11'], 'mormon', 'war')
ev(C(400), 'Moroni: 400 years have passed', ['MORMON 8:6'], 'mormon', 'record')
ev(C(421), 'Moroni seals the records (more than 420 years)', ['MORONI 10:1', 'MORONI 10:2'], 'mormon', 'record', approx=True)

# Jaredite generational track (no years in the text).
JAR = [('Jared and his brother', ['ETHER 1:33', 'ETHER 3:1', 'ETHER 6:12'], 'Cross the sea in eight barges'), ('Orihah', ['ETHER 6:27'], 'The only son willing to be king'),
       ('Kib', ['ETHER 7:3', 'ETHER 7:7'], 'Captive to his son Corihor'), ('Shule', ['ETHER 7:9'], 'Restores his father'),
       ('Omer', ['ETHER 8:4', 'ETHER 9:3'], 'Captive half his days; flees past the hill Shim'), ('Emer', ['ETHER 9:14', 'ETHER 9:22'], 'Sees the “Son of Righteousness”'),
       ('Coriantum', ['ETHER 9:21', 'ETHER 9:24'], 'Lives to 142'), ('Com', ['ETHER 9:25'], 'Reigns 49 years'),
       ('Heth', ['ETHER 9:27', 'ETHER 9:30'], 'Kills his father; famine'), ('Shez', ['ETHER 10:1'], '“A descendant of Heth,” the one survivor'),
       ('Riplakish', ['ETHER 10:4', 'ETHER 10:8'], 'Reigns 42 years; killed'), ('Morianton', ['ETHER 10:9'], '“A descendant of Riplakish,” after many years'),
       ('Kim', ['ETHER 10:13', 'ETHER 10:14'], 'Reigns 8 years; captive'), ('Levi', ['ETHER 10:14'], 'Born in captivity'),
       ('Corom', ['ETHER 10:16', 'ETHER 10:17'], ''), ('Kish', ['ETHER 10:17'], ''), ('Lib', ['ETHER 10:18', 'ETHER 10:19'], 'Hunts in the land southward'),
       ('Hearthom', ['ETHER 10:29', 'ETHER 10:30'], 'Captive'), ('Heth', ['ETHER 10:31'], 'Captive all his days'),
       ('Aaron', ['ETHER 10:31'], 'Captive'), ('Amnigaddah', ['ETHER 10:31'], 'Captive'), ('Coriantum', ['ETHER 10:31'], 'Captive'),
       ('Com', ['ETHER 10:32'], 'Wins back the kingdom'), ('Shiblom', ['ETHER 11:4', 'ETHER 11:9'], 'Slain (spelled Shiblon in Ether 1)'),
       ('Seth', ['ETHER 11:9'], 'Captive'), ('Ahah', ['ETHER 11:10'], ''), ('Ethem', ['ETHER 11:11'], '“A descendant of Ahah”'),
       ('Moron', ['ETHER 11:14', 'ETHER 11:18'], 'Overthrown; captive'), ('Coriantor', ['ETHER 11:18', 'ETHER 11:23'], 'Captive all his days'),
       ('Ether', ['ETHER 11:23', 'ETHER 13:20'], 'Prophesies to Coriantumr, the last king')]
