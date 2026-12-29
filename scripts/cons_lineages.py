# Every family line the Book of Mormon states, however short.
# Each link: (parent or ancestor, child or descendant, relation, verses, keywords that must appear in those verses).
# relation: son | daughter | sons | daughters | children | descendant (one or more generations skipped)
# brother and wife links are shown as notes beside a name.
# Node names that the book reuses carry a short tag in parentheses so each person stays distinct.

F = []
def fam(name, note, links, side=None):
    F.append(dict(name=name, note=note, links=links, side=side or []))

fam('Lehi and Sariah', 'Lehi\'s household, his sons\' families, and the small-plates writers who descend from Jacob.', [
    ('Lehi', 'Laman', 'son', ['1 NEPHI 2:5', 'ALMA 56:3'], ['Laman', 'eldest son']),
    ('Lehi', 'Lemuel', 'son', ['1 NEPHI 2:5', '2 NEPHI 4:9'], ['Lemuel', 'second son']),
    ('Lehi', 'Sam', 'son', ['1 NEPHI 2:5'], ['Sam']),
    ('Lehi', 'Nephi', 'son', ['2 NEPHI 1:30', 'ALMA 10:3'], ['my son, Nephi', 'son of Lehi']),
    ('Lehi', 'Jacob', 'son', ['1 NEPHI 18:7'], ['Jacob']),
    ('Lehi', 'Joseph', 'son', ['1 NEPHI 18:7', '2 NEPHI 3:22'], ['Joseph']),
    ('Lehi', 'Nephi\'s sisters', 'daughters', ['2 NEPHI 5:6'], ['my sisters']),
    ('Laman', 'Laman\'s sons and daughters', 'children', ['2 NEPHI 4:3'], ['sons and the daughters of my firstborn']),
    ('Lemuel', 'Lemuel\'s sons and daughters', 'children', ['2 NEPHI 4:8', '2 NEPHI 4:9'], ['Lemuel']),
    ('Jacob', 'Enos', 'son', ['JACOB 7:27'], ['my son Enos']),
    ('Enos', 'Jarom', 'son', ['JAROM 1:1'], ['my father, Enos']),
    ('Jarom', 'Omni', 'son', ['JAROM 1:15', 'OMNI 1:1'], ['my son Omni']),
    ('Omni', 'Amaron', 'son', ['OMNI 1:3'], ['my son Amaron']),
    ('Omni', 'Chemish', 'son-inferred', ['OMNI 1:8'], ['my brother Chemish']),
    ('Chemish', 'Abinadom', 'son', ['OMNI 1:10'], ['son of Chemish']),
    ('Abinadom', 'Amaleki', 'son', ['OMNI 1:12'], ['son of Abinadom']),
], side=[('Sariah', 'wife of Lehi', ['1 NEPHI 2:5', '1 NEPHI 5:6'], ['Sariah']),
         ('Chemish', "The tree shows Chemish as Omni’s son, but the text does not say so. It only has Amaron call him “my brother” and never names Chemish’s father.", ['OMNI 1:8'], ['my brother Chemish']),
         ('Amaleki', "Amaleki’s line ends with him. He has “no seed” (no children), so he hands the plates to King Benjamin. He also had a brother, whom he does not name, who left with the group going back to the land of Nephi.", ['OMNI 1:25', 'OMNI 1:30'], ['no seed', 'brother'])])

fam('Lehi\'s Later Descendants', 'People the text traces back to Nephi or Lehi, often across many unnamed generations.', [
    ('Nephi', 'Aminadi', 'descendant', ['ALMA 10:3'], ['Aminadi was a descendant of Nephi']),
    ('Aminadi', 'Ishmael (Amulek\'s grandfather)', 'descendant', ['ALMA 10:2'], ['Ishmael, who was a descendant of Aminadi']),
    ('Ishmael (Amulek\'s grandfather)', 'Giddonah', 'son', ['ALMA 10:2'], ['Giddonah, who was the son of Ishmael']),
    ('Giddonah', 'Amulek', 'son', ['ALMA 10:2'], ['son of Giddonah']),
    ('Nephi', 'Alma the Elder', 'descendant', ['MOSIAH 17:2'], ['descendant of Nephi']),
    ('Nephi', 'Mormon', 'descendant', ['MORMON 1:5', 'MORMON 8:13'], ['being a descendant of Nephi', 'my father was a descendant of Nephi']),
], side=[('Mormon', "Mormon calls himself “a pure descendant of Lehi,” who was Nephi’s father.", ['3 NEPHI 5:20'], ['pure descendant of Lehi'])])

fam('Ishmael\'s Family', 'The household that joins Lehi in the wilderness.', [
    ('Ishmael', 'Two sons of Ishmael', 'sons', ['1 NEPHI 7:6'], ['two sons of Ishmael']),
    ('Ishmael', 'Five daughters of Ishmael', 'daughters', ['1 NEPHI 7:6', '1 NEPHI 16:7'], ['three other daughters', 'eldest daughter']),
    ('Ishmael', 'Lamoni', 'descendant', ['ALMA 17:21'], ['descendant of Ishmael']),
], side=[('Ishmael', "Ishmael’s wife makes the journey too. The text mentions her but never gives her name.", ['1 NEPHI 7:6', '1 NEPHI 7:19'], ['his wife']),
         ('Five daughters of Ishmael', "These daughters marry into Lehi’s group: Nephi, Laman, Lemuel, Sam, and Zoram each marry one, and Zoram marries the eldest.", ['1 NEPHI 16:7'], ['Zoram took the eldest'])])

fam('Lamoni\'s Royal Family', 'The Lamanite king over all the land and his sons.', [
    ('King over all the land', 'Lamoni', 'son', ['ALMA 20:8', 'ALMA 22:1'], ['father of Lamoni']),
    ('King over all the land', 'Anti-Nephi-Lehi', 'son', ['ALMA 24:3', 'ALMA 24:5'], ['his son', 'his brother Anti-Nephi-Lehi']),
], side=[('Lamoni', "The text calls King Lamoni a descendant of Ishmael but does not name the generations between them. The Ishmael’s Family tree shows that link.", ['ALMA 17:21'], ['descendant of Ishmael'])])

fam('Zoram\'s Line', 'Laban\'s servant, and the Lamanite kings who claim him as an ancestor.', [
    ('Zoram (Laban\'s servant)', 'Ammoron', 'descendant', ['ALMA 54:23'], ['descendant of Zoram']),
    ('Ammoron', 'Tubaloth', 'son', ['HELAMAN 1:16'], ['Tubaloth, who was the son of Ammoron']),
], side=[('Ammoron', "Ammoron is Amalickiah’s brother, so what the text says about Ammoron’s ancestors applies to Amalickiah too.", ['ALMA 52:3', 'ALMA 54:16'], ['brother of Amalickiah']),
         ('Zoram (Laban\'s servant)', "This is the Zoram who was Laban’s servant. He marries Ishmael’s eldest daughter.", ['1 NEPHI 16:7'], ['Zoram'])])

fam('Zedekiah and the Mulekites', 'The king of Judah, his surviving son, and the people of Zarahemla.', [
    ('Zedekiah', 'Mulek', 'son', ['HELAMAN 8:21', 'HELAMAN 6:10'], ['Mulek', 'son of Zedekiah']),
    ('Mulek', 'Zarahemla', 'descendant', ['MOSIAH 25:2'], ['descendant of Mulek']),
    ('Zarahemla', 'Ammon (the explorer)', 'descendant', ['MOSIAH 7:3', 'MOSIAH 7:13'], ['descendant of Zarahemla']),
    ('Zarahemla', 'Coriantumr (Nephite dissenter)', 'descendant', ['HELAMAN 1:15'], ['descendant of Zarahemla']),
])

fam('The Kings Mosiah and Benjamin', 'Three kings in Zarahemla, Benjamin\'s other sons, and the four sons of Mosiah who refuse the throne.', [
    ('Mosiah I', 'Benjamin', 'son', ['OMNI 1:23'], ['Benjamin, his son']),
    ('Benjamin', 'Mosiah II', 'son', ['MOSIAH 2:30', 'MOSIAH 6:3'], ['my son Mosiah']),
    ('Benjamin', 'Helorum', 'son', ['MOSIAH 1:2'], ['three sons', 'Helorum']),
    ('Benjamin', 'Helaman (son of Benjamin)', 'son', ['MOSIAH 1:2'], ['three sons', 'Helaman']),
    ('Mosiah II', 'Ammon', 'son', ['MOSIAH 27:34'], ['Ammon']),
    ('Mosiah II', 'Aaron', 'son', ['MOSIAH 27:34', 'ALMA 20:2'], ['Aaron']),
    ('Mosiah II', 'Omner', 'son', ['MOSIAH 27:34'], ['Omner']),
    ('Mosiah II', 'Himni', 'son', ['MOSIAH 27:34'], ['Himni']),
])

fam('Zeniff\'s Line', 'The three kings of the colony in the land of Nephi.', [
    ('Zeniff', 'Noah', 'son', ['MOSIAH 11:1', 'MOSIAH 7:9'], ['Noah']),
    ('Noah', 'Limhi', 'son', ['MOSIAH 7:9', 'MOSIAH 19:26'], ['Limhi, the son of Noah']),
])

fam('Alma\'s Line', 'Nine generations, from Alma the Elder to the last record keepers of 4 Nephi.', [
    ('Alma the Elder', 'Alma the Younger', 'son', ['MOSIAH 27:8', 'MOSIAH 28:20', 'ALMA 5:3'], ['son of Alma']),
    ('Alma the Younger', 'Helaman', 'son', ['ALMA 31:7', 'ALMA 58:41'], ['Helaman']),
    ('Alma the Younger', 'Shiblon', 'son', ['ALMA 31:7', 'ALMA 38:5'], ['Shiblon']),
    ('Alma the Younger', 'Corianton', 'son', ['ALMA 31:7', 'ALMA 39:1'], ['Corianton']),
    ('Helaman', 'Helaman (son of Helaman)', 'son', ['ALMA 63:11', 'HELAMAN 2:2'], ['son of Helaman']),
    ('Helaman (son of Helaman)', 'Nephi (son of Helaman)', 'son', ['HELAMAN 3:21', 'HELAMAN 3:37'], ['Nephi']),
    ('Helaman (son of Helaman)', 'Lehi (son of Helaman)', 'son', ['HELAMAN 3:21', 'HELAMAN 4:14'], ['Lehi']),
    ('Nephi (son of Helaman)', 'Nephi (the disciple)', 'son-uncertain', ['3 NEPHI 1:2', '3 NEPHI 1:10'], ['eldest son', 'son of Nephi']),
    ('Timothy', 'Jonas', 'son-uncertain', ['3 NEPHI 19:4'], ['his son, whose name was Jonas']),
    ('Nephi (the disciple)', 'Nephi (writer of 4 Nephi)', 'son-uncertain', ['4 NEPHI 1:19'], ['Nephi']),
    ('Nephi (writer of 4 Nephi)', 'Amos', 'son', ['4 NEPHI 1:19'], ['his son Amos']),
    ('Amos', 'Amos (son of Amos)', 'son', ['4 NEPHI 1:21'], ['his son Amos']),
    ('Amos', 'Ammaron', 'son-inferred', ['4 NEPHI 1:47'], ['his brother, Ammaron']),
    ('Nephi (son of Helaman)', 'Timothy', 'son-inferred', ['3 NEPHI 19:4'], ['whose name was Timothy']),
], side=[('Timothy', "The tree shows Timothy as a son of Nephi (son of Helaman), but the text does not say so. It only calls him the brother of Nephi the disciple, says that Nephi raised Timothy from the dead, and never names their father.", ['3 NEPHI 19:4'], ['whose name was Timothy']),
         ('Alma the Elder', "The text calls Alma a descendant of Nephi but does not name the generations between them. The Lehi’s Later Descendants tree shows that link.", ['MOSIAH 17:2'], ['descendant of Nephi']),
         ('Jonas', "This link is ambiguous. The list of the twelve disciples names “Nephi and his brother” Timothy, “and also his son,” Jonas. “His” can mean Timothy, the man named just before, as the tree shows. It can also mean Nephi, the same man as in “his brother.”", ['3 NEPHI 19:4'], ['his son']),
         ('Nephi (writer of 4 Nephi)', "This link is ambiguous. The heading of 4 Nephi calls the writer the son of Nephi, “one of the Disciples,” which can describe either the writer or his father. The dates favor reading him as the disciple’s son. The test on who wrote 4 Nephi walks through it.", ['4 NEPHI 1:19'], ['Nephi']),
         ('Nephi (the disciple)', "This link is likely but not stated. 3 Nephi 1:2 gives Nephi (son of Helaman) a son named Nephi, who receives the records. The text never says outright that this son is the disciple Nephi.", ['3 NEPHI 1:2'], ['his son Nephi']),
         ('Ammaron', "The tree shows Ammaron as a son of the first Amos, but the text does not say so. It calls him the brother of the second Amos and never names Ammaron’s father.", ['4 NEPHI 1:47'], ['his brother, Ammaron'])])

fam('Mormon and Moroni', 'The last Nephite record keepers.', [
    ('Mormon (the father)', 'Mormon', 'son', ['MORMON 1:5'], ['my father\'s name was Mormon']),
    ('Mormon', 'Moroni (son of Mormon)', 'son', ['MORMON 6:6', 'MORMON 8:1', 'MORMON 8:13'], ['my son Moroni', 'son of Mormon']),
], side=[('Mormon', "Mormon calls himself a descendant of Nephi and “a pure descendant of Lehi” but does not name the generations in between. The Lehi’s Later Descendants tree shows that link.", ['MORMON 1:5', '3 NEPHI 5:20'], ['descendant'])])

fam('Chief Judges\' Families', 'Fathers and sons who sat in the judgment seat, and one son who contended for it.', [
    ('Nephihah', 'Pahoran', 'son', ['ALMA 50:39', 'ALMA 50:40'], ['son of Nephihah', 'Pahoran']),
    ('Pahoran', 'Pahoran (son of Pahoran)', 'son', ['HELAMAN 1:2', 'HELAMAN 1:3'], ['sons of Pahoran']),
    ('Pahoran', 'Paanchi', 'son', ['HELAMAN 1:3'], ['Paanchi']),
    ('Pahoran', 'Pacumeni', 'son', ['HELAMAN 1:3', 'HELAMAN 1:13'], ['Pacumeni']),
    ('Cezoram', 'Cezoram\'s son', 'son', ['HELAMAN 6:15'], ['his son']),
    ('Lachoneus', 'Lachoneus (son of Lachoneus)', 'son', ['3 NEPHI 6:19'], ['son of Lachoneus']),
], side=[('Pahoran', "The tree shows only three of Pahoran’s sons. The text says he had “many” but names just these.", ['HELAMAN 1:4'], ['he had many']),
         ('Seezoram', "Seezoram’s brother Seantum murders him. The text never names their father.", ['HELAMAN 9:26', 'HELAMAN 9:27'], ['brother'])])

fam('Military Families', 'Captains whose sons the text names.', [
    ('Zoram (chief captain)', 'Lehi (son of Zoram)', 'son', ['ALMA 16:5'], ['two sons, Lehi and Aha']),
    ('Zoram (chief captain)', 'Aha', 'son', ['ALMA 16:5'], ['Aha']),
    ('Moroni (chief captain)', 'Moronihah', 'son', ['ALMA 62:43'], ['his son, whose name was Moronihah']),
])

fam('Brothers Among the Twelve', 'Brothers named in the list of disciples.', [], side=[
    ('Mathoni', "Mathoni and Mathonihah are brothers, two of the twelve disciples.", ['3 NEPHI 19:4'], ['Mathonihah, his brother']),
    ('Nephi (the disciple)', "This Nephi and Timothy are brothers. The Alma’s Line tree shows where they fit.", ['3 NEPHI 19:4'], ['Timothy'])])

fam('The Jaredite Royal Line', 'The king line from Jared to Ether, with every side branch the book of Ether names. Ether 1 gives the line as a list; the story in Ether 6-11 follows the same order (see the test on the Jaredite king list on the Tests tab).', [
    ('Jared', 'Jacom', 'son', ['ETHER 6:14'], ['Jacom']),
    ('Jared', 'Gilgah', 'son', ['ETHER 6:14'], ['Gilgah']),
    ('Jared', 'Mahah', 'son', ['ETHER 6:14'], ['Mahah']),
    ('Jared', 'Orihah', 'son', ['ETHER 6:14', 'ETHER 1:32'], ['Orihah']),
    ('Orihah', 'Kib', 'son', ['ETHER 7:3', 'ETHER 1:32'], ['Kib']),
    ('Kib', 'Corihor', 'son', ['ETHER 7:3'], ['Kib begat Corihor']),
    ('Kib', 'Shule', 'son', ['ETHER 7:7', 'ETHER 1:31'], ['begat Shule']),
    ('Corihor', 'Noah (Jaredite)', 'son', ['ETHER 7:14'], ['Noah']),
    ('Noah (Jaredite)', 'Cohor (son of Noah)', 'son', ['ETHER 7:19', 'ETHER 7:20'], ['Cohor, the son of Noah']),
    ('Cohor (son of Noah)', 'Nimrod', 'son', ['ETHER 7:22'], ['Nimrod']),
    ('Shule', 'Omer', 'son', ['ETHER 8:1', 'ETHER 1:30'], ['begat Omer']),
    ('Omer', 'Jared (son of Omer)', 'son', ['ETHER 8:1'], ['Omer begat Jared']),
    ('Omer', 'Esrom', 'son', ['ETHER 8:4'], ['Esrom']),
    ('Omer', 'Coriantumr (son of Omer)', 'son', ['ETHER 8:4'], ['Coriantumr']),
    ('Omer', 'Emer', 'son', ['ETHER 9:14', 'ETHER 1:29'], ['begat Emer']),
    ('Jared (son of Omer)', 'Jared\'s daughter', 'daughter', ['ETHER 8:8', 'ETHER 9:4'], ['daughter of Jared']),
    ('Kimnor', 'Akish', 'son', ['ETHER 8:10'], ['Akish, the son of Kimnor']),
    ('Akish', 'Nimrah', 'son', ['ETHER 9:7', 'ETHER 9:8'], ['Nimrah', 'angry with his father']),
    ('Akish', 'Akish\'s sons', 'sons', ['ETHER 9:7', 'ETHER 9:10', 'ETHER 9:11'], ['sons of Akish']),
    ('Emer', 'Coriantum (son of Emer)', 'son', ['ETHER 9:21', 'ETHER 1:28'], ['begat Coriantum']),
    ('Coriantum (son of Emer)', 'Com (son of Coriantum)', 'son', ['ETHER 9:25', 'ETHER 1:27'], ['begat Com']),
    ('Com (son of Coriantum)', 'Heth (son of Com)', 'son', ['ETHER 9:25', 'ETHER 1:26'], ['begat Heth']),
    ('Heth (son of Com)', 'Shez', 'descendant', ['ETHER 10:1', 'ETHER 1:25'], ['descendant of Heth']),
    ('Shez', 'Shez (son of Shez)', 'son', ['ETHER 10:3'], ['eldest son, whose name was Shez']),
    ('Shez', 'Riplakish', 'son', ['ETHER 10:4', 'ETHER 1:24'], ['begat Riplakish']),
    ('Riplakish', 'Morianton', 'descendant', ['ETHER 10:9', 'ETHER 1:23'], ['descendant of Riplakish']),
    ('Morianton', 'Kim', 'son', ['ETHER 10:13', 'ETHER 1:22'], ['begat Kim']),
    ('Kim', 'Levi', 'son', ['ETHER 10:14', 'ETHER 1:21'], ['begat Levi']),
    ('Levi', 'Corom', 'son', ['ETHER 10:16', 'ETHER 1:20'], ['begat Corom']),
    ('Corom', 'Kish', 'son', ['ETHER 10:17', 'ETHER 1:19'], ['Kish']),
    ('Kish', 'Lib', 'son', ['ETHER 10:18', 'ETHER 1:18'], ['Lib']),
    ('Lib', 'Hearthom', 'son', ['ETHER 10:29', 'ETHER 1:17'], ['begat Hearthom']),
    ('Hearthom', 'Heth (son of Hearthom)', 'son', ['ETHER 10:31', 'ETHER 1:16'], ['begat Heth']),
    ('Heth (son of Hearthom)', 'Aaron (Jaredite)', 'son', ['ETHER 10:31', 'ETHER 1:16'], ['Heth begat Aaron']),
    ('Aaron (Jaredite)', 'Amnigaddah', 'son', ['ETHER 10:31', 'ETHER 1:15'], ['begat Amnigaddah']),
    ('Amnigaddah', 'Coriantum (son of Amnigaddah)', 'son', ['ETHER 10:31', 'ETHER 1:14'], ['begat Coriantum']),
    ('Coriantum (son of Amnigaddah)', 'Com (son of Coriantum, the later)', 'son', ['ETHER 10:31', 'ETHER 1:13'], ['begat Com']),
    ('Com (son of Coriantum, the later)', 'Shiblom', 'son', ['ETHER 11:4', 'ETHER 1:12'], ['begat Shiblom']),
    ('Shiblom', 'Seth', 'son', ['ETHER 1:11'], ['Seth was the son of Shiblon']),
    ('Seth', 'Ahah', 'son', ['ETHER 11:10', 'ETHER 1:10'], ['Ahah']),
    ('Ahah', 'Ethem', 'descendant', ['ETHER 11:11', 'ETHER 1:9'], ['descendant of Ahah', 'son of Ahah']),
    ('Ethem', 'Moron', 'son', ['ETHER 11:14', 'ETHER 1:8'], ['begat Moron']),
    ('Moron', 'Coriantor', 'son', ['ETHER 11:18', 'ETHER 1:7'], ['begat Coriantor']),
    ('Coriantor', 'Ether', 'son', ['ETHER 11:23', 'ETHER 1:6'], ['Coriantor begat Ether']),
], side=[('Noah (Jaredite)', "Noah leads “Cohor his brother” into rebellion. This Cohor is a different man from the Cohor who is Noah’s son.", ['ETHER 7:15'], ['Cohor his brother']),
         ('Kim', "Kim has a brother, whom the text does not name, who rebels and takes him captive.", ['ETHER 10:14'], ['his brother']),
         ('Shiblom', "Shiblom has a brother, whom the text does not name, who rebels against him. Ether 1 spells this king’s name “Shiblon.”", ['ETHER 11:4'], ['brother of Shiblom']),
         ('Shez', "Ether 1:25 calls Shez the son of Heth. The story calls him a descendant of Heth and the only survivor of Heth’s household.", ['ETHER 10:1'], ['save it were Shez']),
         ('Ethem', "The king list calls Ethem the son of Ahah, and the story calls him a descendant of Ahah. A descendant can be a son, so the two agree.", ['ETHER 1:9', 'ETHER 11:11'], ['Ethem']),
         ('Jared\'s daughter', "Jared’s daughter, whom the text does not name, marries Akish.", ['ETHER 9:4'], ['his daughter to wife'])])

fam('The Brother of Jared\'s Family', 'The brother of Jared, his firstborn, and a later descendant.', [
    ('Brother of Jared', 'Pagag', 'son', ['ETHER 6:25'], ['firstborn of the brother of Jared', 'Pagag']),
    ('Brother of Jared', 'Sons and daughters of the brother of Jared', 'children', ['ETHER 6:15', 'ETHER 6:20'], ['twenty and two']),
    ('Brother of Jared', 'The man who overthrows Moron', 'descendant', ['ETHER 11:17', 'ETHER 11:18'], ['descendant of the brother of Jared']),
])

fam('Late Jaredite Rivals', 'Families in the final Jaredite wars whose parents the text does not name.', [
    ('Coriantumr (last Jaredite king)', 'Coriantumr\'s sons', 'sons', ['ETHER 13:19', 'ETHER 13:24'], ['sons of Coriantumr']),
], side=[('Shared', "Shared has a brother named Gilead.", ['ETHER 14:8'], ['Gilead']),
         ('Lib (rival of Coriantumr)', "Lib has a brother named Shiz. This Lib is not the earlier King Lib.", ['ETHER 14:16', 'ETHER 14:17'], ['Shiz'])])

fam('Biblical Lines Named in the Text', 'Old Testament family links that the Book of Mormon names, including those in its Isaiah chapters.', [
    ('Abraham', 'Isaac', 'son', ['JACOB 4:5'], ['his son Isaac']),
    ('Jacob (Israel)', 'Joseph (sold into Egypt)', 'son', ['1 NEPHI 5:14'], ['Joseph who was the son of Jacob']),
    ('Joseph (sold into Egypt)', 'Manasseh', 'son', ['ALMA 10:3'], ['Manasseh, who was the son of Joseph']),
    ('Manasseh', 'Lehi', 'descendant', ['ALMA 10:3'], ['descendant of Manasseh']),
    ('Joseph (sold into Egypt)', 'Laban', 'descendant', ['1 NEPHI 5:16'], ['Laban also was a descendant of Joseph']),
    ('David', 'Solomon', 'son', ['JACOB 1:15', 'JACOB 2:23'], ['Solomon']),
    ('Amoz', 'Isaiah', 'son', ['2 NEPHI 12:1', '2 NEPHI 23:1'], ['son of Amoz']),
    ('Uzziah', 'Jotham', 'son', ['2 NEPHI 17:1'], ['son of Uzziah']),
    ('Jotham', 'Ahaz', 'son', ['2 NEPHI 17:1'], ['Ahaz the son of Jotham']),
    ('Remaliah', 'Pekah', 'son', ['2 NEPHI 17:1'], ['son of Remaliah']),
    ('Jeberechiah', 'Zechariah', 'son', ['2 NEPHI 18:2'], ['son of Jeberechiah']),
    ('Tabeal', 'Son of Tabeal', 'son', ['2 NEPHI 17:6'], ['son of Tabeal']),
], side=[('Cain', "Cain is Abel’s brother.", ['HELAMAN 6:27'], ['his brother Abel'])])

# Brothers named without a stated parent: (person, brother, verses, keywords). The family tree draws a dashed sibling tie.
SIB = [
    ('Mathonihah', 'Mathoni', ['3 NEPHI 19:4'], ['Mathonihah, his brother']),
    ('Amalickiah', 'Ammoron', ['ALMA 52:3'], ['brother of Amalickiah']),
    ('Seantum', 'Seezoram', ['HELAMAN 9:26'], ['Seantum']),
    ('Jared', 'Brother of Jared', ['ETHER 1:33', 'ETHER 1:34'], ['Jared, his brother']),
    ('Cohor (son of Corihor)', 'Noah (Jaredite)', ['ETHER 7:15'], ['Cohor his brother']),
    ('Gilead', 'Shared', ['ETHER 14:8'], ['Gilead']),
    ('Shiz', 'Lib (rival of Coriantumr)', ['ETHER 14:17'], ['Shiz']),
    ('Abel', 'Cain', ['HELAMAN 6:27'], ['his brother Abel']),
]
