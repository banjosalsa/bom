# Leaders and record keepers with the years they served, for the Leaders timeline.
# Years count from Lehi's departure (judge year n = 509 + n; year n from the sign = 600 + n).
# a = 's' when the start year is approximate, 'e' when the end is, 'se' for both. note says what the years rest on.

def J(n): return 509 + n
def C(n): return 600 + n

GROUPS = [
    ('kings', 'Nephite Kings', '#6d5a9e'),
    ('colony', 'Kings of Zeniff\'s Colony', '#ba7517'),
    ('lamanite', 'Lamanite Kings', '#a03a3a'),
    ('judges', 'Chief Judges', '#1d6a87'),
    ('military', 'Chief Captains', '#b4571f'),
    ('keepers', 'Record Keepers', '#2c7a4b'),
]

L = []
def add(g, name, s, e, v, note, a=''):
    L.append(dict(g=g, name=name, s=s, e=e, v=v, note=note, a=a))

# Kings
add('kings', 'Nephi', 30, 55, ['2 NEPHI 5:18', 'JACOB 1:1', 'JACOB 1:9'], 'Nephi’s people want Nephi as king. Nephi anoints a successor when Nephi grows old, about year 55.', 'se')
add('kings', 'Later kings named Nephi', 55, 340, ['JACOB 1:9', 'JACOB 1:11'], 'Each king takes the name Nephi (“second Nephi, third Nephi”). The text names none of them and gives no reign lengths.', 'se')
add('kings', 'Mosiah I', 340, 390, ['OMNI 1:12', 'OMNI 1:19', 'OMNI 1:23'], 'Leads the righteous to Zarahemla and becomes king of both peoples. The text gives no years for his reign.', 'se')
add('kings', 'Benjamin', 390, 476, ['OMNI 1:23', 'OMNI 1:25', 'MOSIAH 6:4'], 'Reigns after his father Mosiah; gives the kingdom to his son in “about” year 476.', 'se')
add('kings', 'Mosiah II', 476, J(0), ['MOSIAH 6:4', 'MOSIAH 29:46'], 'Begins to reign at 30, “about” year 476, and reigns 33 years; the reign of the judges follows.')

# Zeniff's colony
add('colony', 'Zeniff', 410, 445, ['MOSIAH 9:14', 'MOSIAH 10:5', 'MOSIAH 10:22'], 'Reigns about 35 years or more: a war comes in his 13th year, and 22 years of “continual peace” follow it. The years follow from the age of Alma the Elder, worked out in the Tests tab.', 'se')
add('colony', 'Noah', 445, 456, ['MOSIAH 11:1', 'MOSIAH 19:20'], 'Reigns until his own people burn him.', 'se')
add('colony', 'Limhi', 456, 480, ['MOSIAH 19:26', 'MOSIAH 22:11'], 'Reigns under Lamanite tribute until his people escape to Zarahemla.', 'se')

# Lamanite kings. The text rarely dates them; most ends are tied to a Nephite year only by the story around them.
add('lamanite', 'Laman', 410, 444, ['MOSIAH 9:10', 'MOSIAH 9:11', 'MOSIAH 10:5', 'MOSIAH 10:6'], 'Gives Zeniff the land, then turns on him after twelve years; dies after the 22 years of peace that follow, about the 35th year of the colony. The text does not say when his reign began.', 'se')
add('lamanite', 'Laman (son of Laman)', 444, 480, ['MOSIAH 10:6', 'MOSIAH 20:13', 'MOSIAH 24:3'], 'The son of King Laman takes his father\'s name and rules through the years of Noah, Limhi, and Alma\'s people in Helam. The text gives no end.', 'se')
add('lamanite', "Lamoni's father", J(1), J(10), ['ALMA 20:8', 'ALMA 22:1', 'ALMA 24:4', 'ALMA 25:2', 'ALMA 16:1'], 'King “over all the land” when the sons of Mosiah arrive; dies the year the Lamanites prepare to attack his converted people. That attack comes before the same Lamanites destroy Ammonihah, early in the 11th year. The text states neither the start nor the end of his reign.', 'se')
add('lamanite', 'Anti-Nephi-Lehi', J(10), J(15), ['ALMA 24:3', 'ALMA 27:14'], 'Receives the kingdom from his father and leads the converted people until they leave for Zarahemla.', 'se')
add('lamanite', 'Unnamed king slain by Amalickiah', J(15), J(19), ['ALMA 47:1', 'ALMA 47:22'], 'King of the unconverted Lamanites, killed through Amalickiah\'s servants. The text gives neither his name nor his years.', 's')
add('lamanite', 'Amalickiah', J(19), J(25), ['ALMA 47:35', 'ALMA 51:34', 'ALMA 51:37'], 'Wins the throne by fraud; Teancum kills him on the last night of the 25th year.', 's')
add('lamanite', 'Ammoron', J(26), J(31), ['ALMA 52:3', 'ALMA 62:36', 'ALMA 62:39'], 'Appointed king after his brother; Teancum kills him in the 31st year.')
add('lamanite', 'Tubaloth', J(31), J(42), ['HELAMAN 1:16', 'HELAMAN 1:17'], 'Son of Ammoron, king when Coriantumr takes Zarahemla in the 41st year. The text does not say when his reign began or ended.', 'se')
add('lamanite', 'Aaron', C(330), C(385), ['MORMON 2:9', 'MORONI 9:17'], 'Leads 44,000 against Mormon in year 330 after the sign; Mormon\'s last letter still speaks of “the army of Aaron.” The text gives no other years.', 'se')

# Chief judges
add('judges', 'Alma the Younger', J(0), J(9), ['MOSIAH 29:44', 'ALMA 4:20'], 'The first chief judge; gives the seat to Nephihah at the start of the ninth year.')
add('judges', 'Nephihah', J(9), J(24), ['ALMA 4:17', 'ALMA 50:37'], 'Dies in the 24th year.')
add('judges', 'Pahoran', J(24), J(40), ['ALMA 50:40', 'HELAMAN 1:2'], 'His son, also named Pahoran, takes the seat; he dies at the start of the 40th year.')
add('judges', 'Pahoran (son of Pahoran)', J(40), J(40), ['HELAMAN 1:5', 'HELAMAN 1:9'], 'Murdered by Kishkumen in the 40th year.')
add('judges', 'Pacumeni', J(40), J(41), ['HELAMAN 1:13', 'HELAMAN 1:21'], 'Appointed in the 40th year; killed when Coriantumr takes Zarahemla in the 41st year.')
add('judges', 'Helaman (son of Helaman)', J(42), J(53), ['HELAMAN 2:2', 'HELAMAN 3:37'], 'Dies in the 53rd year.')
add('judges', 'Nephi (son of Helaman)', J(53), J(62), ['HELAMAN 3:37', 'HELAMAN 5:1'], 'Yields the seat to Cezoram in the 62nd year to preach.')
add('judges', 'Cezoram', J(62), J(66), ['HELAMAN 5:1', 'HELAMAN 6:15'], 'Murdered on the judgment seat in the 66th year.')
add('judges', 'Son of Cezoram', J(66), J(66), ['HELAMAN 6:15'], 'Murdered the same year as his father.')
add('judges', 'Seezoram', J(66), J(69), ['HELAMAN 9:23', 'HELAMAN 9:26'], 'Murdered by Seantum, Seezoram’s brother, while Nephi preaches, between the 69th and 71st years. The text does not give the year Seezoram took the seat.', 'se')
add('judges', 'Lachoneus', C(0), C(28), ['3 NEPHI 1:1', '3 NEPHI 3:1'], 'Chief judge in year 600 and through the war with Giddianhi. The text does not say when he took the seat or when his term ended.', 'se')
add('judges', 'Lachoneus (son of Lachoneus)', C(28), C(30), ['3 NEPHI 6:19', '3 NEPHI 7:1'], 'Holds his father\'s seat until the chief judge is murdered in the 30th year and the people break into tribes.', 's')

# Chief captains
add('military', 'Captain Moroni', J(18), J(32), ['ALMA 43:17', 'ALMA 62:39', 'ALMA 62:43'], 'Chief captain at 25; hands command to his son Moronihah after the 31st year ends. The text gives no exact year.', 'e')
add('military', 'Moronihah', J(32), J(62), ['ALMA 62:43', 'HELAMAN 4:10', 'HELAMAN 4:18'], 'Takes command after the 31st year and still leads the armies in the 62nd, when they can regain no more than half of the lost lands.', 'se')
add('military', 'Gidgiddoni', C(16), C(21), ['3 NEPHI 3:18', '3 NEPHI 4:13'], 'Great commander of the Nephite armies in the war with the Gadianton robbers.', 'se')
add('military', 'Mormon', C(326), C(362), ['MORMON 2:2', 'MORMON 3:8', 'MORMON 3:11'], 'Leads the Nephite armies from his 16th year until he refuses to lead them, after the battle of year 362.')
add('military', 'Mormon (again)', C(377), C(385), ['MORMON 4:16', 'MORMON 5:1', 'MORMON 5:5', 'MORMON 6:11'], 'Takes command again between years 375 and 379 and leads his people to Cumorah.', 's')

# Record keepers
add('keepers', 'Nephi', 0, 55, ['1 NEPHI 1:1', 'JACOB 1:1'], 'Keeps the record from the start and gives the small plates to Jacob in year 55.')
add('keepers', 'Jacob', 55, 110, ['JACOB 1:1', 'JACOB 7:27'], 'Gives the plates to his son Enos when he is old. The text gives no year.', 'e')
add('keepers', 'Enos', 110, 179, ['JACOB 7:27', 'ENOS 1:25'], 'Writes that 179 years have passed.', 's')
add('keepers', 'Jarom', 179, 238, ['JAROM 1:13', 'JAROM 1:15'], 'Gives the plates to Omni in year 238.', 's')
add('keepers', 'Omni', 238, 282, ['OMNI 1:3'], 'Gives the plates to Amaron after 282 years.')
add('keepers', 'Amaron', 282, 320, ['OMNI 1:3', 'OMNI 1:5', 'OMNI 1:8'], 'Gives the plates to his brother Chemish after 320 years.')
add('keepers', 'Chemish', 320, 330, ['OMNI 1:8', 'OMNI 1:10'], 'Writes one verse; the text gives no years.', 'e')
add('keepers', 'Abinadom', 330, 360, ['OMNI 1:10', 'OMNI 1:12'], 'Son of Chemish; the text gives no years.', 'se')
add('keepers', 'Amaleki', 360, 412, ['OMNI 1:12', 'OMNI 1:25'], 'Born in the days of Mosiah I; gives the plates to Benjamin.', 'se')
add('keepers', 'Benjamin', 412, 476, ['OMNI 1:25', 'MOSIAH 1:16'], 'Receives the plates from Amaleki and gives them to his son Mosiah.', 's')
add('keepers', 'Mosiah II', 476, J(0), ['MOSIAH 1:16', 'MOSIAH 28:20'], 'Gives all the records to Alma the Younger.', 'e')
add('keepers', 'Alma the Younger', J(0), J(19), ['MOSIAH 28:20', 'ALMA 37:1', 'ALMA 45:18'], 'Gives the records to Helaman and departs in the 19th year.')
add('keepers', 'Helaman', J(19), J(35), ['ALMA 37:1', 'ALMA 62:52'], 'Dies in the 35th year.')
add('keepers', 'Shiblon', J(36), J(39), ['ALMA 63:1', 'ALMA 63:11'], 'Takes the records at the start of the 36th year; dies in the 39th.')
add('keepers', 'Helaman (son of Helaman)', J(39), J(53), ['ALMA 63:11', 'HELAMAN 3:37'], 'Dies in the 53rd year.')
add('keepers', 'Nephi (son of Helaman)', J(53), C(0), ['HELAMAN 3:37', '3 NEPHI 1:2'], 'Gives the records to his son Nephi and departs in year 600.')
add('keepers', 'Nephi (the disciple)', C(0), C(110), ['3 NEPHI 1:2', '4 NEPHI 1:19'], 'Dies about 110 years after the sign; his son Amos keeps the record.')
add('keepers', 'Amos', C(110), C(194), ['4 NEPHI 1:19', '4 NEPHI 1:21'], 'Dies 194 years after the coming of Christ.')
add('keepers', 'Amos (son of Amos)', C(194), C(305), ['4 NEPHI 1:21', '4 NEPHI 1:47'], 'Dies after 305 years; his brother Ammaron keeps the record.')
add('keepers', 'Ammaron', C(305), C(320), ['4 NEPHI 1:47', '4 NEPHI 1:48'], 'Hides the records in year 320.')
add('keepers', 'Mormon', C(334), C(385), ['MORMON 1:3', 'MORMON 2:17', 'MORMON 6:6'], 'Takes the plates at about 24 and gives them to Moroni before Cumorah.', 'se')
add('keepers', 'Moroni', C(385), C(421), ['MORMON 6:6', 'MORMON 8:1', 'MORONI 10:1'], 'Finishes his father\'s record and seals it more than 420 years after the sign.', 'se')

# Peoples as lanes with the years each exists as a distinct people, and the flows between them.
# A lane marked 'b' begins before the chart does. One marked 'E' fades along its whole length, because the text gives only a range for its end.
LANES = [
    dict(id='jaredites', name='Jaredites', color='#8b6a12', segs=[(0, 310, 'bT')],
         note='The first of the three groups that came from the Old World. They left the great tower long before Lehi, and they destroyed themselves in the land northward. The text gives no year for their end, but it gives a limit. Coriantumr, their last king, outlived his people and lived nine months with the people of Zarahemla, and Mosiah I, who reached Zarahemla around year 350, read a stone that told of him. The thin strand is Coriantumr alone, the one survivor.',
         v=['ETHER 1:33', 'ETHER 15:29', 'ETHER 15:32', 'OMNI 1:20', 'OMNI 1:21', 'OMNI 1:22']),
    dict(id='family', name='Lehi\'s Family', color='#8a8a8a', segs=[(0, 20, 'e')],
         note='Lehi\'s family and Ishmael\'s family travel together until Lehi dies.', v=['1 NEPHI 7:5', '2 NEPHI 4:12', '2 NEPHI 5:5']),
    dict(id='mulekites', name='People of Zarahemla (Mulekites)', color='#7F77DD', segs=[(10, 350, 'se')],
         note='They leave Jerusalem when Zedekiah is carried captive, after Lehi, and unite with Mosiah\'s people. The text gives no year for either. Zarahemla, their leader, descends from Mulek, the son of King Zedekiah. The text calls them only the people of Zarahemla; readers later named them Mulekites after Mulek.', v=['OMNI 1:15', 'OMNI 1:16', 'OMNI 1:19', 'MOSIAH 25:2', 'HELAMAN 6:10']),
    dict(id='nephites', name='Nephites', color='#1D9E75', segs=[(20, C(34), 's'), (C(231), C(385), 'T')],
         note='Nephi leads his followers away after Lehi dies. After Christ\'s visit there are no “-ites” until the people divide again in year 231 after the sign. The Nephite nation ends at Cumorah.', v=['2 NEPHI 5:6', '4 NEPHI 1:17', '4 NEPHI 1:36', 'MORMON 6:5']),
    dict(id='colony', name='Zeniff\'s Colony', color='#BA7517', segs=[(409, 480, 'se')],
         note='Zeniff leads a group back to the land of Nephi. Under their third king, Limhi, the people escape to Zarahemla. The years follow from the age of Alma the Elder, worked out in the Tests tab.', v=['MOSIAH 9:1', 'MOSIAH 9:3', 'MOSIAH 22:13']),
    dict(id='almas', name='Alma\'s People', color='#D4537E', segs=[(455, 481, 'se')],
         note='About 450 believers flee King Noah with Alma, settle Helam, fall into bondage under Amulon, and escape to Zarahemla.', v=['MOSIAH 18:34', 'MOSIAH 18:35', 'MOSIAH 23:19', 'MOSIAH 24:25']),
    dict(id='ammonites', name='People of Ammon', color='#993556', segs=[(J(10), J(46), 's'), (J(46), C(13), 'q')],
         note='Lamanite converts of the sons of Mosiah. They take a name of their own before the 11th year of the judges and move to Jershon after the 14th. From then on they live “among the people of Nephi” but keep their own name, and their sons, who “called themselves Nephites,” march with Helaman. The last verse to name them has many of them moving north in the 46th year. The pale stretch covers the years when the text does not mention them. In year 13 after the sign, all the converted Lamanites unite with the Nephites and take their name.',
         v=['ALMA 23:17', 'ALMA 27:26', 'ALMA 27:27', 'ALMA 53:16', 'HELAMAN 3:3', 'HELAMAN 3:12', '3 NEPHI 2:12', '3 NEPHI 2:16']),
    dict(id='robbers', name='Gadianton Robbers', color='#5E5E5E', segs=[(J(42), C(21), ''), (C(260), C(385), 's')],
         note='Gadianton takes over Kishkumen\'s band in the 42nd year. The Nephites destroy the robbers in the war of 3 Nephi 4-5. After year 260 the “secret oaths” return, and by Mormon\'s day robbers fill the land.', v=['HELAMAN 2:4', 'HELAMAN 2:13', '3 NEPHI 5:4', '4 NEPHI 1:41', '4 NEPHI 1:42', 'MORMON 2:8']),
    dict(id='one', name='One People', color='#3B8BD0', segs=[(C(34), C(231), '')],
         note='After Christ\'s visit, “there were no robbers, nor murderers, neither were there Lamanites, nor any manner of -ites.”', v=['4 NEPHI 1:17', '4 NEPHI 1:20']),
    dict(id='lamanites', name='Lamanites', color='#D85A30', segs=[(20, C(34), 's'), (C(231), C(421), '')],
         note='Laman and Lemuel\'s followers. They merge into the one people after Christ\'s visit. By year 194 after his coming, “a small part of the people” has revolted and taken the name Lamanites again (the thin line). In the great division of year 231, those who reject the gospel take the name, at the same time that the believers become Nephites again.', v=['2 NEPHI 5:5', '4 NEPHI 1:17', '4 NEPHI 1:20', '4 NEPHI 1:35', '4 NEPHI 1:38', 'MORONI 10:1']),
]
# (from lane, to lane, year, label, verses, then 'strand' for one person whose year the text does not give, or 'implied' and why). 'q' marks years when the text is silent about a people. In a lane, 't' marks a thin line: a small group before it is a people of its own size.
FLOWS = [
    ('jaredites', 'mulekites', 310, 'Coriantumr, the last Jaredite king, lives with the people of Zarahemla', ['OMNI 1:21', 'ETHER 13:21', 'ETHER 15:32'], 'strand'),
    ('family', 'nephites', 20, 'Nephi\'s people separate', ['2 NEPHI 5:5', '2 NEPHI 5:6']),
    ('family', 'lamanites', 20, 'Laman and Lemuel\'s people', ['2 NEPHI 5:5', '2 NEPHI 5:6']),
    ('mulekites', 'nephites', 350, 'Unite under Mosiah I', ['OMNI 1:19']),
    ('nephites', 'colony', 409, 'Zeniff returns to the land of Nephi', ['MOSIAH 9:1', 'MOSIAH 9:3']),
    ('colony', 'almas', 455, 'Alma\'s followers flee Noah', ['MOSIAH 18:33', 'MOSIAH 18:34', 'MOSIAH 18:35']),
    ('colony', 'nephites', 480, 'Limhi\'s people reach Zarahemla', ['MOSIAH 22:11', 'MOSIAH 22:13']),
    ('almas', 'nephites', 481, 'Alma\'s people reach Zarahemla', ['MOSIAH 24:25']),
    ('lamanites', 'ammonites', J(10), 'Lamanite converts', ['ALMA 23:16', 'ALMA 23:17', 'ALMA 27:26']),
    ('nephites', 'robbers', J(42), 'Gadianton\'s band', ['HELAMAN 2:4']),
    ('ammonites', 'nephites', C(13), 'Converted Lamanites unite with the Nephites', ['3 NEPHI 2:12', '3 NEPHI 2:14', '3 NEPHI 2:16'], 'implied',
     'These verses speak of all the Lamanites who had been converted. They do not name the people of Ammon, so the text implies this join but does not state it.'),
    ('nephites', 'one', C(34), 'One people after Christ\'s visit', ['4 NEPHI 1:2', '4 NEPHI 1:17']),
    ('lamanites', 'one', C(34), 'One people after Christ\'s visit', ['4 NEPHI 1:2', '4 NEPHI 1:17']),
    ('one', 'nephites', C(231), 'The great division: believers are called Nephites', ['4 NEPHI 1:35', '4 NEPHI 1:36', '4 NEPHI 1:37']),
    ('one', 'lamanites', C(231), 'The great division: those who reject the gospel are called Lamanites', ['4 NEPHI 1:35', '4 NEPHI 1:38']),
    ('nephites', 'robbers', C(260), 'Secret oaths return', ['4 NEPHI 1:41', '4 NEPHI 1:42']),
]
