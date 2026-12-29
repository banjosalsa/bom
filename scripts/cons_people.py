# Every individual the Book of Mormon names, plus a few key unnamed people, for the People > Individuals view.
#
# Each entry:
#   name    display name (matches the lineage trees where the person appears there)
#   note    one line on who the person is
#   match   names to look for in the text (whole words)
#   scope   verse ranges where a bare match means this person; None means anywhere
#   when    a pattern; a verse that matches it belongs to this person even outside scope
#   default True for the person a shared name falls back to
#   old     True for people of the Old World (the Bible and the brass plates)
#   also    extra verses that refer to the person by name in a way the matcher skips
#   skip    verses the matcher would wrongly count
#   implied (start, end, label, pattern): verses in the range that match the pattern
#           refer to the person without naming him (a narrator's "I," Nephi's "my father")
# Matches right after "land of," "city of," and similar place words are places, not people.

FIRST = r"\b(I|me|my|mine|myself)\b"
P = []


def add(name, note, match=None, scope=None, when=None, default=False, old=False, also=(), skip=(), implied=(), era=None):
    P.append(dict(name=name, note=note, match=match or [name], scope=scope, when=when, default=default,
                  old=old, also=list(also), skip=list(skip), implied=list(implied), era=era))


FOUNDER = r"(father|fathers|seed of|descendants? of|descendant of|children of|days of|record of|plates of|time of|house of|sons of)\s+(Lehi|Nephi)\b|\b(Lehi|Nephi)\b,? (who|which|that) (came|was brought|were brought|departed)|(Lehi|Nephi) (and|or) (Laman|Lemuel|Sam|Jacob|Joseph|Nephi|Lehi)\b(?! [a-z]+ (his|the) son)"

# ---------- Lehi's family ----------
add('Lehi', 'The prophet who leads his family out of Jerusalem about 600 years before Christ.',
    scope=[('1 NEPHI 1:1', 'WORDS OF MORMON 1:18')], when=FOUNDER, default=True,
    implied=[('1 NEPHI 1:1', '1 NEPHI 22:31', 'Called “my father” or “our father” in Nephi\'s account', r"\b(my|our|thy|your) father\b"),
             ('2 NEPHI 1:1', '2 NEPHI 1:1', 'Called “my father” in Nephi\'s account', r"\bmy father\b"),
             ('2 NEPHI 4:1', '2 NEPHI 4:12', 'Called “my father” in Nephi\'s account', r"\bmy father\b"),
             ('1 NEPHI 8:2', '1 NEPHI 8:35', 'Tells his dream in the first person', FIRST),
             ('2 NEPHI 1:1', '2 NEPHI 4:11', 'Blesses his family in the first person', FIRST)])
add('Sariah', 'Lehi\'s wife.', implied=[('1 NEPHI 5:1', '1 NEPHI 5:8', 'Called “my mother”', r"\bmy mother\b")])
add('Laman', 'Lehi\'s eldest son, who rebels against Nephi.', default=True,
    when=r"Laman,? (and|nor) Lemuel|(sons|seed|children|descendants?|brothers?|brethren|daughters|record|tradition|traditions) of Laman\b|Laman,? (his|my|our|thine) (eldest|brother)|(father|brother),? Laman\b")
add('Lemuel', 'Lehi\'s second son, who follows Laman.')
add('Sam', 'Lehi\'s third son, who follows Nephi.')
add('Nephi', 'Lehi\'s son, the first writer of the record, whose people want him as their king.',
    match=['Nephi'], scope=[('1 NEPHI 1:1', 'WORDS OF MORMON 1:18')], when=FOUNDER, default=True, skip=['JACOB 1:11', 'HELAMAN 2:14'],
    implied=[('1 NEPHI 1:1', '1 NEPHI 19:24', 'Writes in the first person', FIRST),
             ('1 NEPHI 22:1', '2 NEPHI 5:34', 'Writes in the first person', FIRST),
             ('2 NEPHI 11:1', '2 NEPHI 11:8', 'Writes in the first person', FIRST),
             ('2 NEPHI 25:1', '2 NEPHI 33:15', 'Writes in the first person', FIRST)])
add('Jacob', 'Lehi\'s son born in the wilderness; priest, teacher, and keeper of the small plates.',
    scope=[('1 NEPHI 18:7', 'OMNI 1:30')],
    implied=[('2 NEPHI 6:1', '2 NEPHI 10:25', 'Preaches in the first person', FIRST),
             ('JACOB 1:1', 'JACOB 7:27', 'Writes in the first person', FIRST)])
add('Joseph', 'Lehi\'s youngest son, born in the wilderness.',
    scope=[('1 NEPHI 18:7', '2 NEPHI 3:3'), ('2 NEPHI 3:22', '2 NEPHI 3:25'), ('2 NEPHI 5:6', 'JACOB 7:27')])
add('Ishmael', 'The man who brings his family into the wilderness with Lehi\'s.', default=True)
add('Zoram (Laban\'s servant)', 'Laban\'s servant, who joins Lehi\'s family.', match=['Zoram'], default=True)
add('Laban', 'The keeper of the brass plates in Jerusalem, slain by Nephi.')
add('Ishmael (Amulek\'s grandfather)', 'A descendant of Nephi and ancestor of Amulek.', match=['Ishmael'],
    scope=[('ALMA 10:2', 'ALMA 10:2')])

# ---------- Small plates and kings ----------
add('Sherem', 'An anti-Christ who confronts Jacob.')
add('Enos', 'Jacob\'s son and keeper of the small plates.', implied=[('ENOS 1:1', 'ENOS 1:27', 'Writes in the first person', FIRST)])
add('Jarom', 'Enos\'s son and keeper of the small plates.', implied=[('JAROM 1:1', 'JAROM 1:15', 'Writes in the first person', FIRST)])
add('Omni', 'Jarom\'s son and keeper of the small plates.', implied=[('OMNI 1:1', 'OMNI 1:3', 'Writes in the first person', FIRST)])
add('Amaron', 'Omni\'s son and keeper of the small plates.', implied=[('OMNI 1:4', 'OMNI 1:8', 'Writes in the first person', FIRST)])
add('Chemish', 'Amaron\'s brother and keeper of the small plates.', implied=[('OMNI 1:9', 'OMNI 1:9', 'Writes in the first person', FIRST)])
add('Abinadom', 'Chemish\'s son and keeper of the small plates.', implied=[('OMNI 1:10', 'OMNI 1:11', 'Writes in the first person', FIRST)])
add('Amaleki', 'Abinadom\'s son, the last writer on the small plates.', scope=[('OMNI 1:12', 'OMNI 1:30')], default=True,
    implied=[('OMNI 1:12', 'OMNI 1:30', 'Writes in the first person', FIRST)])
add('Mosiah I', 'The king who leads the righteous to Zarahemla.', match=['Mosiah'], scope=[('OMNI 1:12', 'OMNI 1:30')])
add('Zarahemla', 'The leader of the Mulekites when Mosiah I finds them.', match=['Zarahemla'],
    scope=[], when=r"descendants? of Zarahemla|Zarahemla (did|gave)", also=['OMNI 1:14', 'OMNI 1:18', 'MOSIAH 25:2'])
add('Mulek', 'Zedekiah\'s son, who comes out of Jerusalem with the founders of Zarahemla.', match=['Mulek'],
    scope=[], also=['MOSIAH 25:2', 'HELAMAN 6:10', 'HELAMAN 8:21'])
add('Coriantumr (last Jaredite king)', 'The last Jaredite king, found by the people of Zarahemla.', match=['Coriantumr'], default=True, era='jar')
add('Coriantumr (son of Omer)', 'A son of the Jaredite king Omer.', match=['Coriantumr'], scope=[('ETHER 8:4', 'ETHER 8:6')], era='jar')
add('Benjamin', 'King of Zarahemla, Mosiah I\'s son; gives the great address at the temple.',
    implied=[('MOSIAH 2:9', 'MOSIAH 5:15', 'Speaks in the first person at the temple', FIRST)])
add('Mosiah II', 'Benjamin\'s son, king, seer, and translator, who ends the line of kings.', match=['Mosiah'], default=True)
add('Helorum', 'A son of King Benjamin.')
add('Helaman (son of Benjamin)', 'A son of King Benjamin.', match=['Helaman'], scope=[('MOSIAH 1:2', 'MOSIAH 1:2')])

# ---------- Zeniff's colony ----------
add('Zeniff', 'Leads a colony back to the land of Nephi and becomes its first king.',
    implied=[('MOSIAH 9:1', 'MOSIAH 10:22', 'Writes in the first person', FIRST)])
add('Noah', 'Zeniff\'s son, the wicked king who burns Abinadi.', default=True)
add('Limhi', 'Noah\'s son, the last king of Zeniff\'s colony.')
add('Ammon (the explorer)', 'Leads the group from Zarahemla that finds Limhi\'s people.', match=['Ammon'],
    scope=[('MOSIAH 7:2', 'MOSIAH 24:25')])
add('Amaleki (explorer)', 'One of Ammon\'s companions from Zarahemla.', match=['Amaleki'], scope=[('MOSIAH 7:6', 'MOSIAH 7:6')])
add('Helem', 'One of Ammon\'s companions from Zarahemla.')
add('Hem', 'One of Ammon\'s companions from Zarahemla.')
add('Abinadi', 'The prophet who condemns King Noah and dies by fire.',
    implied=[('MOSIAH 12:2', 'MOSIAH 16:15', 'Preaches to Noah\'s court in the first person', FIRST)])
add('Gideon', 'Limhi\'s captain; later slain by Nehor.', scope=[('MOSIAH 19:4', 'ALMA 2:1')])
add('Amulon', 'Leader of Noah\'s priests, later ruler over Alma\'s people.')
add('Laman (Lamanite king)', 'The Lamanite king in the days of Zeniff and Noah, and his son of the same name.',
    match=['Laman'], scope=[('MOSIAH 7:21', 'MOSIAH 24:9')])
add('Alma the Elder', 'One of Noah\'s priests, converted by Abinadi; founds the church.', match=['Alma'],
    scope=[('MOSIAH 17:2', 'MOSIAH 27:7')], when=r"\bAlma\b,? (the elder|his father)|\b(my|his|thy) father,? Alma\b|father of Alma")

# ---------- Reign of the judges ----------
add('Alma the Younger', 'Alma the Elder\'s son, the first chief judge and high priest.', match=['Alma'], default=True,
    implied=[('MOSIAH 27:24', 'MOSIAH 27:31', 'Tells of his conversion', FIRST),
             ('ALMA 5:3', 'ALMA 5:62', 'Preaches in Zarahemla', FIRST), ('ALMA 7:1', 'ALMA 7:27', 'Preaches in Gideon', FIRST),
             ('ALMA 9:8', 'ALMA 9:30', 'Preaches in Ammonihah', FIRST), ('ALMA 12:3', 'ALMA 13:31', 'Preaches in Ammonihah', FIRST),
             ('ALMA 29:1', 'ALMA 29:17', 'Writes his wish', FIRST), ('ALMA 32:8', 'ALMA 33:23', 'Preaches to the Zoramite poor', FIRST),
             ('ALMA 36:1', 'ALMA 42:31', 'Counsels his sons', FIRST)])
add('Ammon', 'Son of Mosiah II; missionary to the Lamanites who serves King Lamoni.', match=['Ammon'], default=True,
    implied=[('ALMA 26:1', 'ALMA 26:37', 'Glories in the Lord in the first person', FIRST)])
add('Aaron', 'Son of Mosiah II; missionary who teaches Lamoni\'s father.', match=['Aaron'], default=True)
add('Omner', 'Son of Mosiah II; missionary to the Lamanites.')
add('Himni', 'Son of Mosiah II; missionary to the Lamanites.')
add('Nehor', 'Teaches priestcraft and slays Gideon.')
add('Amlici', 'Seeks to be king and leads the Amlicites to war.')
add('Zeram', 'A Nephite spy sent to watch the Amlicites.')
add('Amnor', 'A Nephite spy sent to watch the Amlicites.')
add('Manti (spy)', 'A Nephite spy sent to watch the Amlicites.', match=['Manti'], scope=[('ALMA 2:22', 'ALMA 2:22')])
add('Limher', 'A Nephite spy sent to watch the Amlicites.')
add('Nephihah', 'The second chief judge.', scope=[('ALMA 4:17', 'ALMA 50:40')])
add('Amulek', 'A man of Ammonihah who becomes Alma\'s companion.',
    implied=[('ALMA 10:2', 'ALMA 10:11', 'Tells his story in the first person', FIRST), ('ALMA 34:2', 'ALMA 34:41', 'Testifies in the first person', FIRST)])
add('Aminadi', 'A descendant of Nephi who read writing on the temple wall.')
add('Giddonah (father of Amulek)', 'Amulek\'s father.', match=['Giddonah'], scope=[('ALMA 10:2', 'ALMA 10:2')])
add('Giddonah (high priest)', 'High priest in the land of Gideon who sends Korihor away.', match=['Giddonah'], scope=[('ALMA 30:23', 'ALMA 30:23')])
add('Zeezrom', 'A lawyer of Ammonihah who is converted.')
add('Antionah', 'A chief ruler of Ammonihah who questions Alma.')
add('Lamoni', 'Lamanite king over the land of Ishmael, converted by Ammon.')
add('Abish', 'A Lamanite woman, servant to Lamoni\'s queen, long converted in secret.')
add('Anti-Nephi-Lehi', 'Lamoni\'s brother, made king by his father; leads the converted Lamanites to bury their weapons.', match=['Anti-Nephi-Lehi'])
add('Antiomno', 'Lamanite king over the land of Middoni.')
add('Muloki', 'A missionary imprisoned with Aaron in Middoni.')
add('Ammah', 'A missionary imprisoned with Aaron in Middoni.')
add('Korihor', 'An anti-Christ who demands a sign and is struck dumb.')
add('Zoram (chief captain)', 'Chief captain of the Nephite armies who, with Alma\'s guidance, rescues the captives the Lamanites took.', match=['Zoram'],
    scope=[('ALMA 16:5', 'ALMA 16:8')])
add('Aha', 'Zoram the chief captain\'s son.')
add('Zoram (Zoramite leader)', 'The leader of the Zoramites, a Nephite dissenter.', match=['Zoram'], scope=[('ALMA 30:59', 'ALMA 31:1')])
add('Isabel', 'The harlot in the land of Siron whom Corianton follows.')
add('Helaman', 'Alma the Younger\'s son; record keeper and leader of the two thousand stripling warriors.', match=['Helaman'],
    scope=[('ALMA 31:7', 'ALMA 63:10')], default=False, also=['ALMA 63:17'],
    implied=[('ALMA 56:2', 'ALMA 58:41', 'Writes his letter to Moroni in the first person', FIRST)])
add('Shiblon', 'Alma the Younger\'s son and record keeper.')
add('Corianton', 'Alma the Younger\'s son, rebuked for following Isabel.')
add('Zerahemnah', 'Lamanite commander defeated by Captain Moroni.')
add('Moroni (chief captain)', 'Chief captain of the Nephite armies; raises the title of liberty.', match=['Moroni'],
    scope=[('ALMA 43:16', 'HELAMAN 4:20')],
    implied=[('ALMA 54:5', 'ALMA 54:14', 'Writes to Ammoron in the first person', FIRST), ('ALMA 60:1', 'ALMA 60:36', 'Writes to Pahoran in the first person', FIRST)])
add('Lehi (son of Zoram)', 'Son of Zoram the chief captain. The list takes him to be the Lehi who commands under Captain Moroni, though the text never says so.', match=['Lehi'], scope=[('ALMA 16:5', 'ALMA 16:5'), ('ALMA 43:35', 'ALMA 62:42')])
add('Amalickiah', 'A Nephite dissenter who becomes Lamanite king by treachery.')
add('Lehonti', 'A Lamanite leader whom Amalickiah poisons.')
add('Ammoron', 'Amalickiah\'s brother and successor as Lamanite king.',
    implied=[('ALMA 54:16', 'ALMA 54:24', 'Writes to Moroni in the first person', FIRST)])
add('Teancum', 'A Nephite commander who slays Amalickiah and Ammoron.')
add('Jacob (Zoramite captain)', 'A Zoramite who leads Lamanite troops and is slain at Mulek.', match=['Jacob'], scope=[('ALMA 52:20', 'ALMA 52:35')])
add('Laman (soldier)', 'A descendant of Laman who tricks the Lamanite guards for Moroni.', match=['Laman'], scope=[('ALMA 55:4', 'ALMA 55:9')])
add('Morianton', 'Leads a breakaway people northward and is slain by Teancum.', match=['Morianton'], scope=[('ALMA 50:25', 'ALMA 51:1'), ('ALMA 51:29', 'ALMA 51:29')])
add('Morianton (Jaredite)', 'A Jaredite king who rules in fairness.', match=['Morianton'], scope=[('ETHER 1:1', 'ETHER 15:34')], era='jar')
add('Pahoran', 'The third chief judge.', default=True, when=r"(sons of|father,?) Pahoran|Pahoran (had )?died|Pahoran was dead",
    implied=[('ALMA 61:2', 'ALMA 61:21', 'Writes to Moroni in the first person', FIRST)])
add('Pachus', 'Leader of the king-men who seizes Zarahemla.')
add('Antipus', 'Nephite commander at Judea, killed in battle.')
add('Gid', 'A Nephite chief captain under Helaman.', match=['Gid'], scope=[('ALMA 57:28', 'ALMA 58:39')])
add('Teomner', 'A Nephite commander under Helaman.')
add('Moronihah', 'Captain Moroni\'s son and successor as chief captain.', scope=[('ALMA 62:43', 'HELAMAN 4:20')])
add('Hagoth', 'A shipbuilder who sails northward.')
add('Pahoran (son of Pahoran)', 'Chief judge after his father, murdered by Kishkumen.', match=['Pahoran'],
    scope=[('HELAMAN 1:4', 'HELAMAN 1:13')], also=['HELAMAN 1:3'])
add('Paanchi', 'A son of Pahoran who seeks the judgment seat.')
add('Pacumeni', 'A son of Pahoran; chief judge, slain by Coriantumr.')
add('Kishkumen', 'Murders Pahoran, son of Pahoran; Gadianton later leads his band.')
add('Coriantumr (Nephite dissenter)', 'A Nephite dissenter who leads a Lamanite army into Zarahemla.', match=['Coriantumr'],
    scope=[('HELAMAN 1:15', 'HELAMAN 1:33')])
add('Tubaloth', 'Ammoron\'s son, king of the Lamanites.')
add('Gadianton', 'Leader of the secret band of robbers that bears his name.')
add('Helaman (son of Helaman)', 'Helaman\'s son; record keeper and chief judge.', match=['Helaman'],
    scope=[('ALMA 63:11', '4 NEPHI 1:49')], default=True, skip=['ALMA 63:17', 'HELAMAN 2:14'])
add('Nephi (son of Helaman)', 'Prophet, chief judge, and record keeper; receives the sealing power.', match=['Nephi'],
    scope=[('HELAMAN 3:21', '3 NEPHI 1:3')],
    implied=[('HELAMAN 7:13', 'HELAMAN 7:29', 'Preaches from his garden tower', FIRST), ('HELAMAN 8:11', 'HELAMAN 8:28', 'Preaches from his garden tower', FIRST)])
add('Lehi (son of Helaman)', 'Nephi\'s brother and missionary companion.', match=['Lehi'], scope=[('HELAMAN 3:21', 'HELAMAN 16:25')])
add('Cezoram', 'Chief judge, murdered on the judgment seat.')
add('Seezoram', 'Chief judge murdered by his brother Seantum.')
add('Seantum', 'Seezoram\'s brother and murderer.')
add('Aminadab', 'A Nephite dissenter who tells the Lamanites in the prison how to pray.')
add('Samuel the Lamanite', 'A Lamanite prophet who preaches from Zarahemla\'s wall.', match=['Samuel'], default=True,
    implied=[('HELAMAN 13:5', 'HELAMAN 15:17', 'Preaches from the wall', FIRST)])

# ---------- Christ to Ammaron ----------
add('Nephi (the disciple)', 'The son of Nephi (son of Helaman); named first among the twelve disciples.', match=['Nephi'],
    scope=[('3 NEPHI 1:2', '4 NEPHI 1:18')])
add('Lachoneus', 'Chief judge and governor during the war with Giddianhi.', default=True)
add('Giddianhi', 'Leader of the Gadianton robbers, slain in battle.',
    implied=[('3 NEPHI 3:2', '3 NEPHI 3:10', 'Writes to Lachoneus in the first person', FIRST)])
add('Gidgiddoni', 'Chief captain of the Nephite armies against the robbers.')
add('Zemnarihah', 'Giddianhi\'s successor, hanged by the Nephites.')
add('Lachoneus (son of Lachoneus)', 'Chief judge after his father.', match=['Lachoneus'], scope=[('3 NEPHI 6:19', '3 NEPHI 6:19')])
add('Jacob (king)', 'Leader whom a secret band makes its king; he flees north.', match=['Jacob'],
    scope=[('3 NEPHI 7:9', '3 NEPHI 9:9')])
add('Jesus Christ', 'The Son of God, who appears to the Nephites after his resurrection.', match=['Jesus', 'Christ'], era='christ',
    implied=[('3 NEPHI 9:2', '3 NEPHI 10:7', 'Speaks from heaven in the darkness', FIRST),
             ('3 NEPHI 11:10', '3 NEPHI 28:12', 'Teaches the Nephites in the first person', FIRST)])
add('Timothy', 'Nephi the disciple\'s brother, raised from the dead; one of the twelve.')
add('Jonas', 'One of the twelve; son of either Timothy or Nephi the disciple.', match=['Jonas'], scope=[('3 NEPHI 19:4', '3 NEPHI 19:4')])
add('Jonas (disciple)', 'A second disciple named Jonas among the twelve.', match=['Jonas'], scope=[('3 NEPHI 19:4', '3 NEPHI 19:4')])
add('Mathoni', 'One of the twelve disciples.')
add('Mathonihah', 'One of the twelve disciples, Mathoni\'s brother.')
add('Kumen', 'One of the twelve disciples.')
add('Kumenonhi', 'One of the twelve disciples.')
add('Jeremiah (disciple)', 'One of the twelve disciples.', match=['Jeremiah'], scope=[('3 NEPHI 19:4', '3 NEPHI 19:4')])
add('Shemnon', 'One of the twelve disciples.')
add('Zedekiah (disciple)', 'One of the twelve disciples.', match=['Zedekiah'], scope=[('3 NEPHI 19:4', '3 NEPHI 19:4')])
add('Isaiah (disciple)', 'One of the twelve disciples.', match=['Isaiah'], scope=[('3 NEPHI 19:4', '3 NEPHI 19:4')])
add('Nephi (writer of 4 Nephi)', 'The son of Nephi the disciple, who keeps the record after him.', match=['Nephi'],
    scope=[('4 NEPHI 1:19', '4 NEPHI 1:49')])
add('Amos', 'Keeper of the record for 84 years, until year 194 after Christ.', scope=[('4 NEPHI 1:19', '4 NEPHI 1:21')], default=True)
add('Amos (son of Amos)', 'Keeper of the record until year 305 after Christ.', match=['Amos'], scope=[('4 NEPHI 1:21', '4 NEPHI 1:49')])
add('Ammaron', 'Keeper of the record who hides it and instructs the boy Mormon.')

# ---------- Mormon and Moroni ----------
add('Mormon', 'Prophet, general, and abridger of the record that bears his name.', match=['Mormon'],
    scope=[('WORDS OF MORMON 1:1', 'WORDS OF MORMON 1:18'), ('3 NEPHI 5:12', 'MORONI 10:34')],
    implied=[('WORDS OF MORMON 1:1', 'WORDS OF MORMON 1:18', 'Writes in the first person', FIRST),
             ('3 NEPHI 5:13', '3 NEPHI 5:26', 'Writes in the first person', FIRST),
             ('MORMON 1:1', 'MORMON 7:10', 'Writes in the first person', FIRST),
             ('MORONI 7:2', 'MORONI 9:26', 'Preaches and writes to his son in the first person', FIRST)],
    )
add('Mormon (the father)', 'Mormon\'s father, who carries him into Zarahemla.', match=['Mormon'],
    scope=[('MORMON 1:5', 'MORMON 1:5')], when=r"\bmy father was Mormon|father'?s name was Mormon")
add('Moroni (son of Mormon)', 'Mormon\'s son, the last writer of the record.', match=['Moroni'], default=True, era='mormon',
    implied=[('MORMON 8:1', 'MORMON 9:37', 'Writes in the first person', FIRST),
             ('ETHER 4:1', 'ETHER 5:6', 'Writes in the first person', FIRST),
             ('ETHER 12:6', 'ETHER 12:41', 'Writes in the first person', FIRST),
             ('MORONI 1:1', 'MORONI 6:9', 'Writes in the first person', FIRST),
             ('MORONI 10:1', 'MORONI 10:34', 'Writes in the first person', FIRST)])
add('Archeantus', 'A Nephite leader slain in battle, named in Mormon\'s letter.')
add('Luram', 'A Nephite leader slain in battle, named in Mormon\'s letter.')
add('Emron', 'A Nephite leader slain in battle, named in Mormon\'s letter.')
add('Gidgiddonah', 'A Nephite commander who falls at Cumorah.')
add('Lamah', 'A Nephite commander who falls at Cumorah.')
add('Gilgal (commander)', 'A Nephite commander who falls at Cumorah.', match=['Gilgal'], scope=[('MORMON 6:14', 'MORMON 6:14')])
add('Limhah', 'A Nephite commander who falls at Cumorah.')
add('Jeneum', 'A Nephite commander who falls at Cumorah.')
add('Cumenihah', 'A Nephite commander who falls at Cumorah.')
add('Moronihah (commander)', 'A Nephite commander who falls at Cumorah.', match=['Moronihah'], scope=[('MORMON 6:14', 'MORMON 6:14')])
add('Antionum (commander)', 'A Nephite commander who falls at Cumorah.', match=['Antionum'], scope=[('MORMON 6:14', 'MORMON 6:14')])
add('Shiblom (commander)', 'A Nephite commander who falls at Cumorah.', match=['Shiblom'], scope=[('MORMON 6:14', 'MORMON 6:14')])
add('Shem (commander)', 'A Nephite commander who falls at Cumorah.', match=['Shem'], scope=[('MORMON 6:14', 'MORMON 6:14')])
add('Josh (commander)', 'A Nephite commander who falls at Cumorah.', match=['Josh'], scope=[('MORMON 6:14', 'MORMON 6:14')])

# ---------- Jaredites ----------
JAR = [('ETHER 1:1', 'ETHER 15:34')]
add('Jared', 'Founder of the Jaredites, who leaves the great tower with his brother.', era='jar', scope=[('ETHER 1:33', 'ETHER 6:30'), ('OMNI 1:22', 'OMNI 1:22'), ('MOSIAH 28:17', 'MOSIAH 28:17')], default=True)
add('The brother of Jared', 'Jared\'s brother, the prophet who sees the finger of the Lord. The text never gives his name.', era='jar',
    match=['brother of Jared'], implied=[('ETHER 3:2', 'ETHER 3:5', 'Prays in the first person', FIRST)])
SC = {'Shez (son of Shez)': [('ETHER 10:3', 'ETHER 10:3')], 'Lib': [('ETHER 1:17', 'ETHER 1:18'), ('ETHER 10:16', 'ETHER 10:30')], 'Lib (rival of Coriantumr)': [('ETHER 14:10', 'ETHER 14:17')], 'Heth (son of Com)': [('ETHER 1:25', 'ETHER 1:26'), ('ETHER 9:25', 'ETHER 10:1')], 'Heth (son of Hearthom)': [('ETHER 1:16', 'ETHER 1:17'), ('ETHER 10:31', 'ETHER 10:31')], 'Coriantum (son of Emer)': [('ETHER 1:27', 'ETHER 1:28'), ('ETHER 9:21', 'ETHER 9:25')], 'Coriantum (son of Amnigaddah)': [('ETHER 1:13', 'ETHER 1:14'), ('ETHER 10:31', 'ETHER 11:1')], 'Cohor (son of Corihor)': [('ETHER 7:15', 'ETHER 7:15')], 'Cohor (son of Noah)': [('ETHER 7:20', 'ETHER 7:22')], 'Com (son of Coriantum)': [('ETHER 1:26', 'ETHER 1:27'), ('ETHER 9:25', 'ETHER 9:26')], 'Com (son of Coriantum, the later)': [('ETHER 1:11', 'ETHER 1:13'), ('ETHER 10:31', 'ETHER 11:23')]}
for nm, note in [('Ether', 'The last Jaredite prophet, whose record Moroni abridges.'), ('Coriantor', 'Ether\'s father, held captive all his days.'),
                 ('Moron', 'A Jaredite king, father of Coriantor.'), ('Ethem', 'A wicked Jaredite king.'), ('Ahah', 'A wicked Jaredite king.'),
                 ('Amnigaddah', 'A Jaredite in Ether\'s king line.'), ('Hearthom', 'A Jaredite king.'), ('Kim', 'A Jaredite king.'),
                 ('Riplakish', 'A wicked Jaredite king who taxes his people heavily.'), ('Corom', 'A Jaredite king.'), ('Kish', 'A Jaredite king.'),
                 ('Lib', 'A Jaredite king, a great hunter.'), ('Lib (rival of Coriantumr)', 'Shiz\'s brother, who takes the kingdom by murder and fights Coriantumr.'), ('Shez', 'A Jaredite king who rebuilds his people.'), ('Shez (son of Shez)', 'Shez\'s eldest son, who rebels and is slain by a robber.'),
                 ('Heth (son of Com)', 'A Jaredite who murders his father to take the kingdom.'), ('Heth (son of Hearthom)', 'A Jaredite who lives in captivity all his days.'), ('Emer', 'A Jaredite king who sees the Son of Righteousness.'),
                 ('Omer', 'Jaredite king, Shule\'s son, overthrown by his son Jared.'), ('Shule', 'A righteous Jaredite king.'),
                 ('Kib', 'Orihah\'s son, a Jaredite king held captive by his son Corihor.'), ('Orihah', 'The first Jaredite king, Jared\'s son.'),
                 ('Akish', 'A Jaredite who forms a secret combination, overthrows Omer, and has Jared (son of Omer) murdered.'), ('Coriantum (son of Emer)', 'Emer\'s son, a righteous Jaredite king.'), ('Coriantum (son of Amnigaddah)', 'A Jaredite in Ether\'s king line.'),
                 ('Shiz', 'Lib\'s brother, who pursues Coriantumr to the end.'), ('Shared', 'Rebels against Coriantumr.'),
                 ('Gilead', 'Shared\'s brother, murdered by his high priest.'), ('Cohor (son of Corihor)', 'Noah\'s brother, drawn into Noah\'s rebellion.'), ('Cohor (son of Noah)', 'King over half the divided kingdom, slain in battle.'), ('Corihor', 'Kib\'s son, who rebels against his father.'),
                 ('Noah (Jaredite)', 'Corihor\'s son, who takes part of the kingdom.'), ('Levi', 'A Jaredite king, Kim\'s son.'),
                 ('Aaron (Jaredite)', 'A Jaredite in Ether\'s king line.'), ('Com (son of Coriantum)', 'A Jaredite king whose son Heth murders him.'), ('Com (son of Coriantum, the later)', 'A Jaredite king who fights the robbers in his days.'), ('Pagag', 'The brother of Jared\'s eldest son.'),
                 ('Jacom', 'A son of Jared, who refuses to be king.'), ('Gilgah', 'A son of Jared, who refuses to be king.'), ('Mahah', 'A son of Jared, who refuses to be king.'),
                 ('Kimnor', 'A Jaredite, Akish\'s father.'), ('Esrom', 'A son of Omer.'), ('Nimrod', 'Cohor\'s son, who gives up the kingdom to Shule.'),
                 ('Seth', 'A Jaredite in Ether\'s king line.'), ('Shiblom', 'A Jaredite king slain in wars.'), ('Jared (son of Omer)', 'Omer\'s son, who takes his father\'s kingdom.'),
                 ('Jared\'s daughter', 'Daughter of Jared (son of Omer), who plots with Akish. The text never gives her name.')]:
    base = nm.split(' (')[0]
    if nm in SC:
        add(nm, note, match=[base], scope=SC[nm], era='jar'); continue
    if nm == 'Jared (son of Omer)':
        add(nm, note, match=['Jared'], scope=[('ETHER 8:1', 'ETHER 9:12')], era='jar')
    elif nm == 'Jared\'s daughter':
        add(nm, note, era='jar', match=['daughter of Jared'], implied=[('ETHER 8:8', 'ETHER 8:17', 'Called “the daughter” or “his daughter”', r"\b(his|the|my) daughter\b")])
    elif nm == 'Noah (Jaredite)':
        add(nm, note, match=['Noah'], scope=[('ETHER 7:14', 'ETHER 7:20')], era='jar')
    elif nm == 'Aaron (Jaredite)':
        add(nm, note, match=['Aaron'], scope=JAR, era='jar')
    elif nm == 'Nimrod':
        add(nm, note, scope=[('ETHER 7:22', 'ETHER 7:22')], era='jar')
    elif nm == 'Seth':
        add(nm, note, scope=JAR, era='jar')
    elif nm == 'Shiblom':
        add(nm, note, scope=JAR, era='jar')
    elif nm == 'Moron':
        add(nm, note, scope=JAR, era='jar')
    else:
        add(nm, note, scope=JAR if nm in ('Ether', 'Kim', 'Kish', 'Corom', 'Shez', 'Omer', 'Emer', 'Levi', 'Moron') else None, era='jar')

# ---------- Old World ----------
for nm, note, kw in [
    ('Adam', 'The first man.', {}), ('Eve', 'The first woman.', {}), ('Cain', 'Murders his brother, Abel.', {}), ('Abel', 'Murdered by his brother, Cain.', {}),
    ('Noah (patriarch)', 'The patriarch of the flood.', dict(match=['Noah'], scope=[('ALMA 10:22', 'ALMA 10:22'), ('ETHER 6:7', 'ETHER 6:7')], also=['3 NEPHI 22:9'])),
    ('Nimrod (hunter)', '“The mighty hunter” after whom a valley is named.', dict(match=['Nimrod'], scope=[], also=['ETHER 2:1'])),
    ('Levi (son of Jacob)', 'The ancestor of “the sons of Levi” in Malachi\'s prophecy.', dict(match=['Levi'], scope=[('3 NEPHI 24:3', '3 NEPHI 24:3')])),
    ('Melchizedek', 'King of Salem and high priest.', {}), ('Abraham', 'The patriarch of Israel.', {}), ('Sarah', 'Named with Abraham as the mother of Israel.', {}),
    ('Isaac', 'Abraham\'s son.', {}),
    ('Jacob (Israel)', 'Isaac\'s son, the patriarch Israel.', dict(match=['Jacob'], default=True, when=r"(house|God|seed|sons|children|remnant|tribes?|tribe|Holy One|Mighty One|daughter|dust|Shepherd|Stone|stone|king|glory|fathers?) of Jacob|Jacob,? (my servant|whom I|his|my chosen)|Isaac,? and (the God of )?Jacob|O Jacob|unto Jacob|Jacob shall|Jacob,? and Israel|Jacob and Israel|Jacob,? (the son of Isaac|Israel)|Jacob\b[^.;]{0,40}Joseph who was carried")),
    ('Samuel (prophet)', 'A prophet of old whom Jesus names.', dict(match=['Samuel'], scope=[('3 NEPHI 20:24', '3 NEPHI 20:24')])),
    ('Joseph (sold into Egypt)', 'Jacob\'s son, sold into Egypt; Lehi\'s ancestor.', dict(match=['Joseph'], default=True,
        when=r"Joseph\b[^.;:]{0,60}(Egypt|carried)|(seed|house|remnant|tribe|loins|son|sons|stick) of Joseph|Joseph,? (who|the son of Jacob|that was)")),
    ('Manasseh', 'Joseph of Egypt\'s son; Lehi\'s ancestor.', dict(also=['ALMA 10:3'])),
    ('Pharaoh', 'The king of Egypt in the Exodus.', {}), ('Moses', 'The prophet who leads Israel out of Egypt.', {}),
    ('David', 'A ruler of old, whose throne Isaiah speaks of; Solomon\'s father.', {}), ('Solomon', 'David\'s son, known for his temple and his many wives.', {}), ('Jesse', 'Named in Isaiah\'s prophecies of “the stem of Jesse” and “a root of Jesse.”', {}),
    ('Isaiah', 'The prophet whose words Nephi, Jacob, and Christ quote.', dict(match=['Isaiah'], default=True)),
    ('Amoz', 'Isaiah\'s father.', {}), ('Uzziah', 'King of Judah in Isaiah\'s day.', {}), ('Jotham', 'Uzziah\'s son and the father of Ahaz.', {}),
    ('Ahaz', 'King of Judah in Isaiah\'s day.', {}), ('Rezin', 'King of Syria in Isaiah\'s day.', {}), ('Pekah', 'King of Israel in Isaiah\'s day.', {}),
    ('Remaliah', 'Pekah\'s father.', {}), ('Tabeal', 'Father of the man whom Syria and Israel plot to make king of Judah.', {}),
    ('Shearjashub', 'Isaiah\'s son.', {}), ('Maher-shalal-hash-baz', 'Isaiah\'s son.', dict(match=['Maher-shalal'])),
    ('Uriah', 'A priest, a faithful witness in Isaiah.', {}), ('Zechariah', 'Son of Jeberechiah, a faithful witness in Isaiah.', {}),
    ('Jeberechiah', 'Zechariah\'s father.', {}),
    ('Zedekiah', 'King of Judah when Lehi leaves Jerusalem.', dict(match=['Zedekiah'], default=True)),
    ('Jeremiah', 'Prophet in Jerusalem in Lehi\'s day.', dict(match=['Jeremiah'], default=True)),
    ('Zenos', 'A prophet of Israel quoted from the brass plates.', {}), ('Zenock', 'A prophet of Israel quoted from the brass plates.', {}),
    ('Neum', 'A prophet of Israel quoted from the brass plates.', {}), ('Ezias', 'A prophet whom Nephi (son of Helaman) names with Zenock, Isaiah, and Jeremiah.', {}),
    ('Elijah', 'The prophet who, Malachi says, will return.', {}), ('Malachi', 'The prophet whose words Christ gives the Nephites.', {}),
    ('Mary', 'The mother of Jesus.', {}), ('John (the apostle)', 'One of the twelve apostles of the Lamb, who will write the end of the world.', dict(match=['John'])),
]:
    kw = dict(kw)
    add(nm, note, old=True, **kw)

# Unnamed people whom the text describes but never names.
add('Lamoni\'s father', 'King over all the land of the Lamanites, taught by Aaron. The text never gives his name.',
    match=['father of Lamoni', 'Lamoni\'s father'],
    implied=[('ALMA 22:1', 'ALMA 22:27', 'Called “the king” while Aaron teaches him', r"\bthe king\b"),
             ('ALMA 20:8', 'ALMA 20:27', 'Called “the king” or “his father”', r"\b(the king|his father|my father)\b")])
add('Lamoni\'s queen', 'Lamoni\'s wife, who believes Ammon. The text never gives her name.',
    match=['queen'], scope=[('ALMA 18:43', 'ALMA 19:30')])
add('Wife of Lamoni\'s father', 'The queen of the king over all the land, who orders Aaron and his brethren killed when she finds her husband lying as if dead. The text never gives her name.',
    match=['queen'], scope=[('ALMA 22:19', 'ALMA 22:24')])
add('The Lamanite queen', 'The Lamanite king\'s widow, whom Amalickiah deceives and marries. The text never gives her name.',
    match=['queen'], scope=[('ALMA 47:32', 'ALMA 47:35'), ('ALMA 52:12', 'ALMA 52:12')])

# ---------- Verse-by-verse corrections from a full review of every shared name ----------
FIX = {
    # name: (also, skip)
    'Aaron': ([], ['MORMON 2:9', 'MORONI 9:17']),
    'Gideon': (['ALMA 2:20', 'ALMA 14:16'], []),
    'Helaman': (['ALMA 63:11', 'HELAMAN 2:2'], []),
    'Lachoneus': (['3 NEPHI 6:19'], []),
    'Mosiah I': (['MOSIAH 2:32'], []),
    'Mosiah II': ([], ['MOSIAH 2:32']),
    'Joseph': (['ALMA 3:6'], ['2 NEPHI 25:21']),
    'Moroni (chief captain)': ([], ['ALMA 50:14']),
    'Nephihah': ([], ['ALMA 50:14']),
    'Joseph (sold into Egypt)': (['2 NEPHI 25:21'], ['ALMA 3:6']),
    'Ammon': ([], ['2 NEPHI 21:14', 'HELAMAN 5:21']),
    'Ammon (the explorer)': (['HELAMAN 5:21'], []),
    'Shez': ([], ['ETHER 10:3']),
    'Corihor': ([], ['ETHER 13:17']),
    'Laman': ([], ['1 NEPHI 2:8', 'ALMA 55:10', 'ALMA 55:12', 'ALMA 55:15']),
    'Laman (soldier)': (['ALMA 55:10', 'ALMA 55:12', 'ALMA 55:15'], []),
    'Pahoran': ([], ['HELAMAN 1:3', 'HELAMAN 2:3']),
    'Pahoran (son of Pahoran)': (['HELAMAN 2:3'], []),
    'Noah': ([], ['ETHER 7:21']),
    'Noah (Jaredite)': (['ETHER 7:21'], []),
    'Alma the Elder': (['MOSIAH 27:8', 'MOSIAH 27:14', 'MOSIAH 28:20', 'MOSIAH 29:47'], []),
    'Alma the Younger': ([], ['MOSIAH 27:14', 'MOSIAH 29:47']),
    'Lehi': (['ALMA 50:19', 'HELAMAN 6:10', 'HELAMAN 8:22'], ['ALMA 50:15', 'HELAMAN 4:14', 'HELAMAN 5:18', 'HELAMAN 5:20', 'HELAMAN 5:23', 'HELAMAN 5:26',
             'HELAMAN 5:36', 'HELAMAN 5:37', 'HELAMAN 5:44', 'HELAMAN 6:6', 'HELAMAN 11:23', 'ETHER 12:14', 'HELAMAN 1:28']),
    'Lehi (son of Zoram)': (['HELAMAN 1:28'], ['ALMA 50:15', 'ALMA 50:19']),
    'Lehi (son of Helaman)': (['HELAMAN 4:14', 'HELAMAN 5:18', 'HELAMAN 5:20', 'HELAMAN 5:23', 'HELAMAN 5:26', 'HELAMAN 5:36', 'HELAMAN 5:37',
                               'HELAMAN 5:44', 'HELAMAN 6:6', 'HELAMAN 11:23', 'ETHER 12:14'], ['HELAMAN 6:10']),
    'Nephi': (['HELAMAN 8:22'], ['HELAMAN 4:14', 'HELAMAN 5:18', 'HELAMAN 5:20', 'HELAMAN 5:23', 'HELAMAN 5:26', 'HELAMAN 5:36', 'HELAMAN 5:37',
               'HELAMAN 5:44', 'HELAMAN 6:6', 'HELAMAN 11:23', 'ETHER 12:14', '3 NEPHI 5:10']),
    'Nephi (son of Helaman)': (['HELAMAN 4:14', 'HELAMAN 5:18', 'HELAMAN 5:20', 'HELAMAN 5:23', 'HELAMAN 5:26', 'HELAMAN 5:36', 'HELAMAN 5:37',
                                'HELAMAN 5:44', 'HELAMAN 6:6', 'HELAMAN 11:23', 'ETHER 12:14', '3 NEPHI 1:10', '3 NEPHI 2:9'], ['HELAMAN 8:22', '3 NEPHI 1:3']),
    'Nephi (the disciple)': (['3 NEPHI 5:10'], []),
    'Nephi (writer of 4 Nephi)': ([], ['4 NEPHI 1:21']),
    'Jacob': (['WORDS OF MORMON 1:3', 'ALMA 3:6'], ['2 NEPHI 24:1', '1 NEPHI 20:20', '1 NEPHI 21:5']),
    'Jacob (Israel)': (['1 NEPHI 20:20', '1 NEPHI 21:5'], ['WORDS OF MORMON 1:3', 'ALMA 3:6', 'ALMA 52:22']),
    'Jacob (Zoramite captain)': (['ALMA 52:22'], []),
}
for _p in P:
    if _p['name'] in FIX:
        a, s = FIX[_p['name']]
        _p['also'] += a; _p['skip'] += s
add('Aaron (Lamanite king)', 'King of the Lamanites in Mormon\'s day, whose army commits atrocities.', match=['Aaron'], scope=[], also=['MORMON 2:9', 'MORONI 9:17'])

# Speeches by other people inside a narrator's own writing, left out of that narrator's implied verses.
NOT_MINE = {
    'Lehi': [('1 NEPHI 17:55', '1 NEPHI 17:55')],
    'Nephi': [('1 NEPHI 3:2', '1 NEPHI 3:6'), ('1 NEPHI 5:4', '1 NEPHI 5:5'), ('1 NEPHI 8:2', '1 NEPHI 8:35'), ('2 NEPHI 1:1', '2 NEPHI 4:11')],
    'Jesus Christ': [('3 NEPHI 26:6', '3 NEPHI 26:12')],
}
for _p in P:
    _p['not_mine'] = NOT_MINE.get(_p['name'], [])
add('Helam', 'One of the first people Alma baptizes at the waters of Mormon.', scope=[('MOSIAH 18:12', 'MOSIAH 18:14')])
add('Amgid', 'A Jaredite king whom Com defeats.', era='jar')
add('Nimrah', 'A son of Akish, who flees to Omer after his father starves his brother.', era='jar')
add('Zenephi', 'A Nephite leader whose army carries off provisions, named in Mormon\'s letter.')
add('Amoron', 'A Nephite who brings Mormon news of the Lamanite atrocities at Sherrizah.')
add('Gazelem', 'The name the Lord gives a future servant who will have a stone to bring hidden things to light.')
for _p in P:
    if _p['name'] == 'Shiblom': _p['also'] += ['ETHER 1:11', 'ETHER 1:12']; _p['match'] = ['Shiblom', 'Shiblon']; _p['scope'] = [('ETHER 1:1', 'ETHER 15:34')]
    if _p['name'] == 'Shiblon': _p['skip'] += ['ETHER 1:11', 'ETHER 1:12']
    if _p['name'] == 'Moron': _p['skip'] += ['ETHER 7:17']
    if _p['name'] == 'Amulon': _p['skip'] += ['MOSIAH 23:31']
for _p in P:
    if _p['name'] == 'Shiblon': _p['default'] = True
for _p in P:
    if _p['name'] == 'Alma the Elder': _p['also'] += ['3 NEPHI 5:12']
    if _p['name'] == 'Alma the Younger': _p['skip'] += ['3 NEPHI 5:12']
    if _p['name'] == 'Nephi': _p['skip'] += ['2 NEPHI 5:8']
