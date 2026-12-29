# Storyline timeline: peoples as lines that split and merge, characters riding them, and the books that cover each span.
# Years count from Lehi's departure (judge year n = 509 + n; year n from the sign = 600 + n).
# Slots set the vertical position: 0 Mulekites, 1 Nephites, 2 middle branches, 3 Lamanites. Jaredites sit before year 0.
# approx: the text gives no year for at least one bend; note says what the placement rests on.

def J(n): return 509 + n
def C(n): return 600 + n

PEOPLES = [
    dict(id='nephites', name='Nephites', color='#1D9E75', off=-3,
         path=[(0, 2), (18, 2), (26, 1), (C(34), 1), (C(40), 2), (C(225), 2), (C(231), 1), (C(385), 1)],
         note='Nephi leads his followers away after Lehi dies. After Christ\'s visit there are no “-ites” for about two centuries, until the people divide again in year 231. The Nephite nation ends at Cumorah.',
         v=['2 NEPHI 5:6', '4 NEPHI 1:17', '4 NEPHI 1:35', '4 NEPHI 1:36', 'MORMON 6:5'], approx=True),
    dict(id='lamanites', name='Lamanites', color='#D85A30', off=3,
         path=[(0, 2), (18, 2), (26, 3), (C(34), 3), (C(40), 2), (C(185), 2), (C(195), 3), (C(421), 3)],
         note='Laman and Lemuel\'s followers. They merge into the one people after Christ\'s visit; “a small part” takes the name Lamanites again while the first Amos keeps the record (4 Nephi 1:20), and the division is complete in year 231.',
         v=['2 NEPHI 5:5', '4 NEPHI 1:17', '4 NEPHI 1:20', '4 NEPHI 1:38', 'MORONI 10:1'], approx=True),
    dict(id='mulekites', name='People of Zarahemla (Mulekites)', color='#7F77DD', off=0,
         path=[(11, 0), (335, 0), (350, 1)],
         note='They leave Jerusalem when Zedekiah is carried captive, which the text places after Lehi\'s departure but gives no year for. Mosiah I finds them and the two peoples unite under him.',
         v=['OMNI 1:15', 'OMNI 1:16', 'OMNI 1:19'], approx=True),
    dict(id='colony', name='Zeniff\'s Colony', color='#BA7517', off=-1,
         path=[(418, 1), (424, 2), (474, 2), (481, 1)],
         note='Zeniff leads a group back to the land of Nephi. Three kings later, Limhi\'s people escape to Zarahemla. The placement follows the test on Alma the Elder’s age on the Tests tab.',
         v=['MOSIAH 9:1', 'MOSIAH 9:3', 'MOSIAH 22:13'], approx=True),
    dict(id='almas', name='Alma\'s People', color='#D4537E', off=1,
         path=[(455, 2), (460, 1.55), (476, 1.55), (482, 1)],
         note='About 450 believers flee King Noah with Alma, settle Helam, fall into bondage under Amulon, and escape to Zarahemla.',
         v=['MOSIAH 18:34', 'MOSIAH 18:35', 'MOSIAH 23:19', 'MOSIAH 24:25'], approx=True),
    dict(id='ammonites', name='People of Ammon', color='#993556', off=1,
         path=[(J(14), 3), (J(15), 1.25), (J(20), 1.25), (J(24), 1)],
         note='Lamanite converts of the sons of Mosiah. They move to Jershon among the Nephites, and their sons later march with Helaman.',
         v=['ALMA 27:26', 'ALMA 28:1', 'ALMA 53:22'], approx=False),
    dict(id='robbers', name='Gadianton Robbers', color='#5E5E5E', off=0,
         path=[(J(42), 1), (J(45), 2.45), (C(17), 2.45), (C(21), 2)],
         path2=[(C(258), 2), (C(264), 2.45), (C(385), 2.45)],
         note='Gadianton takes over Kishkumen\'s band in the 42nd year. The Nephites destroy the robbers in the war of 3 Nephi 4-5. After year 250 the “secret oaths” return, and by Mormon\'s day robbers fill the land.',
         v=['HELAMAN 2:4', 'HELAMAN 2:13', '3 NEPHI 5:4', '4 NEPHI 1:41', '4 NEPHI 1:42', 'MORMON 2:8'], approx=True),
]

JAREDITES = dict(name='Jaredites', note='The book of Ether gives no years, so the Jaredite line sits before Lehi on this chart, one tick per generation from Jared to Ether. Coriantumr, the last king, survives to be found by the people of Zarahemla.',
                 v=['ETHER 1:33', 'ETHER 15:32', 'OMNI 1:21'])

CHARS = [
    dict(name='Nephi', path=[(0, 2), (18, 2), (26, 1), (62, 1)], v=['1 NEPHI 1:1', 'JACOB 1:12'], note='Leads the Nephites; gives the plates to Jacob in year 55 and dies soon after.', approx=True),
    dict(name='Coriantumr', path=[('jar', 2), (330, 0.45), (345, 0.45)], v=['ETHER 13:21', 'OMNI 1:21'], note='The last Jaredite king lives nine months with the people of Zarahemla, as Ether foretold.', approx=True),
    dict(name='Alma the Elder', path=[(427, 2), (455, 2), (460, 1.55), (476, 1.55), (482, 1), (509, 1)], v=['MOSIAH 17:2', 'MOSIAH 18:35', 'MOSIAH 29:45'], note='A young priest of Noah who believes Abinadi, leads fellow believers to safety, and dies at 82.', approx=True),
    dict(name='Ammon and his brothers', path=[(J(1), 1), (J(2), 3), (J(14), 3), (J(15), 1.25), (J(20), 1)], v=['ALMA 17:6', 'ALMA 17:8', 'ALMA 17:4', 'ALMA 27:26'], note='The four sons of Mosiah spend 14 years among the Lamanites and return with their converts.', approx=False),
    dict(name='Captain Moroni', path=[(J(18), 1), (J(36), 1)], v=['ALMA 43:17', 'ALMA 63:3'], note='Chief captain at 25; dies in the 36th year.', approx=False),
    dict(name='Samuel the Lamanite', path=[(J(83), 3), (J(86), 1.25), (J(89), 3)], v=['HELAMAN 13:2', 'HELAMAN 13:4', 'HELAMAN 16:7'], note='Comes into Zarahemla, preaches from the city wall, and returns to his own country.', approx=True),
    dict(name='Mormon', path=[(C(310), 1), (C(385), 1)], v=['MORMON 1:2', 'MORMON 8:3'], note='Born about year 310 (see the test on Mormon’s age on the Tests tab); killed after Cumorah.', approx=True),
    dict(name='Moroni', path=[(C(360), 1), (C(385), 1), (C(421), 1)], v=['MORMON 6:6', 'MORMON 8:3', 'MORONI 10:1'], note='Mormon\'s son survives his people and writes alone until more than 420 years after the sign.', approx=True),
]

# Books (narrators) and the years each covers. flash = a stretch told as a flashback.
BOOKS = [
    dict(name='1 Nephi', s=0, e=30, v=['1 NEPHI 1:4', '2 NEPHI 5:30'], note='Covers roughly the first decade but was written about 30 years after the departure.'),
    dict(name='2 Nephi', s=10, e=55, v=['2 NEPHI 5:28', '2 NEPHI 5:34', 'JACOB 1:1'], note='From the landing to about year 55, when Jacob takes over the plates.', approx=True),
    dict(name='Jacob', s=55, e=110, v=['JACOB 1:1', 'JACOB 7:27'], note='From year 55 to Jacob\'s old age.', approx=True),
    dict(name='Enos', s=110, e=179, v=['ENOS 1:25'], note='Ends in year 179.', approx=True),
    dict(name='Jarom', s=179, e=238, v=['JAROM 1:5', 'JAROM 1:13'], note='Years 179 to 238.'),
    dict(name='Omni', s=238, e=412, v=['OMNI 1:3', 'OMNI 1:5', 'OMNI 1:25'], note='Five writers, ending with Amaleki in Benjamin\'s reign.', approx=True),
    dict(name='Mosiah', s=476, e=509, flash=[(409, 481, 'Zeniff\'s record and Alma\'s story, Mosiah 9-24')], v=['MOSIAH 6:4', 'MOSIAH 29:46', 'MOSIAH 9:1'], note='Mosiah\'s reign; chapters 9-24 step back to tell the colony\'s story.'),
    dict(name='Alma', s=J(1), e=J(39), flash=[(J(1), J(14), 'Sons of Mosiah, Alma 17-26'), (J(26), J(29), 'Helaman\'s letter, Alma 56-58')], v=['ALMA 1:1', 'ALMA 17:6', 'ALMA 56:1', 'ALMA 63:10'], note='Judge years 1-39, with two long flashbacks.'),
    dict(name='Helaman', s=J(40), e=J(90), v=['HELAMAN 1:1', 'HELAMAN 16:24'], note='Judge years 40-90.'),
    dict(name='3 Nephi', s=J(91), e=C(35), v=['3 NEPHI 1:1', '3 NEPHI 10:18'], note='From 600 years after Lehi through Christ\'s visit.'),
    dict(name='4 Nephi', s=C(35), e=C(320), v=['4 NEPHI 1:1', '4 NEPHI 1:48'], note='Nearly three centuries in 49 verses.'),
    dict(name='Mormon', s=C(320), e=C(400), v=['MORMON 1:2', 'MORMON 8:6'], note='Mormon\'s own record, finished by Moroni.'),
    dict(name='Moroni', s=C(400), e=C(421), v=['MORONI 1:1', 'MORONI 10:1'], note='Moroni\'s last writings.'),
    dict(name='Ether', s='jar', e='jar', v=['ETHER 1:1', 'ETHER 1:2'], note='Moroni\'s abridgment of the 24 Jaredite plates; undated.'),
]
