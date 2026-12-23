# Schematic map geometry and era data.
# Coordinates are hand-placed in a 0..1000 x 0..1200 box (north up) so that every
# stated north/south/east/west relation holds. analyze.py checks this. Nothing here is
# a claim about real-world locations, and the map is not to scale.
# Where people go from one place to another and the text does not suggest a long trip,
# the two places sit near each other.
# The Old World and Jaredite-origin insets sit at negative x and are not placed
# relative to the main map.

POS = {
 # ---------- land northward ----------
 'land_north': (505, 135), 'many_waters': (545, 230), 'bones_land': (632, 358),
 'ripliancum': (590, 192), 'ogath': (515, 262), 'cumorah': (565, 298), 'ablom': (805, 285),
 'shurr': (782, 148), 'comnor': (738, 182), 'corihor': (725, 235), 'agosh': (285, 345), 'akish': (345, 392), 'jar_east_shore': (795, 330),
 'jar_landing': (222, 250), 'jacobugath': (420, 70),
 'shem': (355, 262), 'jashon': (400, 330), 'shim': (470, 312), 'antum': (440, 315),
 # the retreat of Mormon 2:3-6 runs “towards the north countries,” and the next stop, Jashon, is in the land northward
 'angola': (330, 316), 'david': (282, 286), 'joshua': (224, 306),
 'jordan': (596, 332), 'boaz': (545, 372),
 'moron': (425, 420), 'mulek_landing': (655, 410),
 'desolation': (518, 440), 'teancum_c': (595, 442),
 'neck': (500, 497),
 # ---------- Bountiful band ----------
 'hagoth': (442, 524), 'bountiful': (770, 556),
 # ---------- Zarahemla & the Sidon ----------
 'land_south': (500, 785),
 'sidon': (515, 700), 'sidon_head': (466, 952),
 'zarahemla': (470, 722), 'sidom': (420, 692), 'minon': (472, 820),
 'gideon': (552, 752), 'amnihu': (588, 680),
 'melek': (355, 795), 'ammonihah': (350, 636), 'noah_l': (410, 638), 'hermounts': (262, 648),
 'manti': (425, 900), 'south_wild': (550, 942), 'riplah': (556, 884),
 'east_wild': (862, 800), 'strip': (680, 942),
 # ---------- east coast ----------
 'mulek_c': (835, 622), 'gid': (842, 690), 'omner': (848, 736), 'morianton': (856, 778),
 'lehi_c': (856, 824), 'moroni_c': (846, 905), 'nephihah': (760, 895), 'aaron': (640, 850),
 'jershon': (780, 672), 'antionum': (812, 846), 'siron': (795, 940),
 'east_sea': (935, 760), 'west_sea': (65, 760),
 # ---------- south-west frontier ----------
 'judea': (210, 866), 'zeezrom': (345, 893), 'cumeni': (285, 918), 'antiparah': (160, 905),
 # ---------- land of Nephi ----------
 'nephi': (560, 1052), 'shilom': (594, 1022), 'hill_shilom': (594, 998), 'shemlon': (662, 1046),
 'mormon': (492, 998), 'jeru_l': (432, 1042), 'helam': (360, 1002), 'valley_alma': (332, 968),
 'amulon': (300, 1045), 'ishmael': (705, 1104), 'middoni': (610, 1096), 'promised': (172, 1060),
 # ---------- Old World inset (x < 0, not placed relative to the map) ----------
 'jeru_ow': (-205, 95), 'lemuel_ow': (-215, 185), 'redsea': (-305, 235), 'shazer': (-194, 258),
 'nahom': (-165, 400), 'bounty_ow': (-70, 425), 'irreantum': (-40, 482),
 # ---------- Jaredite origins inset ----------
 'nimrod': (-262, 682), 'moriancumer': (-105, 725),
 # ---------- places found by the full reading ----------
 'river_laman': (-250, 210), 'inheritance': (-165, 125), 'tower': (-262, 780), 'shelem': (-95, 658), 'nehor': (395, 372), 'ephraim': (368, 350), 'lib_city': (468, 475), 'lib_shore': (375, 430), 'zeniff_camp': (540, 1012), 'back_pass': (584, 1068), 'sebus': (724, 1124), 'ani_anti': (474, 1082), 'midian': (735, 1072), 'melek_wild': (280, 812), 'valley_w': (456, 866), 'valley_e': (524, 904), 'manti_wild': (388, 932), 'plains_mb': (787, 594), 'mulek_wild': (790, 614), 'plains_nephihah': (735, 915), 'city_beyond': (140, 935), 'sea_north': (600, 14), 'sea_south': (520, 1192),
 'heth': (482, 390), 'hill_manti': (420, 752), 'onidah': (540, 1102), 'antipas': (556, 1134), 'antipas_v': (528, 1144),
 # region known, exact spot unknown (see APPROX)
 'lemuel_c': (640, 1002), 'shimnilom': (700, 1026), 'gilgal_v': (446, 360), 'heshlon': (500, 366),
 'hill_onidah': (790, 868), 'garden_nephi': (476, 743),
}

# Places the text names but does not tie to any place on the map. The map does not draw them.
UNPLACED = ['sherrizah', 'moriantum', 'zerin', 'moronihah_c', 'gilgal_c', 'onihah', 'mocum', 'gadiandi', 'gadiomnah', 'jacob_c', 'gimgimno', 'laman_c', 'josh', 'gad', 'kishkumen_c']

# Places drawn with a hollow marker: the text gives the region, but the spot within it is a guess.
APPROX = ['lemuel_c', 'shimnilom', 'gilgal_v', 'heshlon']
# What the text suggests about where each of these places lies: (strength, explanation, verses).
# region = the text gives the region; likely = a good clue, not a statement; weak = a hint only; none = no clue.
_BY_KIND = 'The list in 3 Nephi 9 groups the cities by how they were destroyed, not by where they were, and no other verse names this city.'
CLUES = {
 'lemuel_c': ('region', 'In the land of Nephi, probably near Shilom and Shemlon. Alma 23:12 names it right after those two lands, which lie close to the city of Nephi, in a list of the Lamanites who were converted. The Amalekites and Amulonites “in that part of the land” where they lived were not converted, so the city is probably not near Jerusalem or Amulon.', ['ALMA 23:11', 'ALMA 23:12', 'ALMA 23:14', 'ALMA 24:1']),
 'shimnilom': ('region', 'In the land of Nephi, probably near Shilom and Shemlon. Alma 23:12 names it with those two lands and the city of Lemuel, in a list of the Lamanites who were converted. The Amalekites and Amulonites “in that part of the land” where they lived were not converted, so the city is probably not near Jerusalem or Amulon.', ['ALMA 23:11', 'ALMA 23:12', 'ALMA 23:14', 'ALMA 24:1']),
 'gilgal_v': ('region', 'In the land northward, where the Jaredites lived; they kept the land southward “for a wilderness, to get game.” The plains of Heshlon are within a pursuit of it. When the same war starts again two years later, the fighting reaches the wilderness of Akish and the land of Moron, which suggests, but does not state, that the valley is in that area.', ['ETHER 10:21', 'ETHER 13:27', 'ETHER 13:28', 'ETHER 13:29', 'ETHER 14:3', 'ETHER 14:6']),
 'heshlon': ('region', 'In the land northward, where the Jaredites lived; they kept the land southward “for a wilderness, to get game.” The valley of Gilgal is within a pursuit of it. When the same war starts again two years later, the fighting reaches the wilderness of Akish and the land of Moron, which suggests, but does not state, that the plains are in that area.', ['ETHER 10:21', 'ETHER 13:28', 'ETHER 13:29', 'ETHER 14:3', 'ETHER 14:6']),
 'angola': ('likely', 'Probably in the land northward. The Nephites reach it on a retreat “towards the north countries,” words that Ether 9:35 also uses for the land northward. The text gives no sign of a crossing between here and Joshua. No verse mentions crossing the narrow neck, so the land southward remains possible.', ['MORMON 2:3', 'MORMON 2:4', 'ETHER 9:35']),
 'david': ('likely', 'Probably in the land northward. It falls between Angola and Joshua on the retreat “towards the north countries,” words that Ether 9:35 also uses for the land northward. No verse mentions crossing the narrow neck, so the land southward remains possible.', ['MORMON 2:3', 'MORMON 2:5', 'MORMON 2:6', 'ETHER 9:35']),
 'joshua': ('likely', 'Probably in the land northward, on the west coast. The Nephites reach it on a retreat “towards the north countries,” words that Ether 9:35 also uses for the land northward. The next place the text names is Jashon, near the hill Shim in the land northward, and by then Mormon has already gone to that hill for the plates. No verse mentions crossing the narrow neck, so the land southward remains possible.', ['MORMON 2:3', 'MORMON 2:6', 'MORMON 2:16', 'MORMON 2:17', 'MORMON 1:3', 'ETHER 9:35']),
 'moronihah_c': ('likely', 'Probably in the land southward. 3 Nephi 8 describes the ruin of Zarahemla, Moroni, and Moronihah, then sums up with “a great and terrible destruction in the land southward” before it turns to the land northward. That covers half of the map, which is too wide for a marker.', ['3 NEPHI 8:8', '3 NEPHI 8:9', '3 NEPHI 8:10', '3 NEPHI 8:11', '3 NEPHI 8:12']),
 'sherrizah': ('weak', 'Possibly in the land northward. Mormon names it in a letter from his last wars, when he has sacred records to hand over to Moroni, and after year 350 the Nephites held only the land northward. The letter has no date, so this is only a hint. Lamanite armies stand between Sherrizah and Mormon.', ['MORONI 9:7', 'MORONI 9:16', 'MORONI 9:17', 'MORONI 9:24', 'MORMON 2:29']),
 'moriantum': ('weak', 'Possibly in the land northward. Mormon names it in a letter from his last wars, when he has sacred records to hand over to Moroni, and after year 350 the Nephites held only the land northward. The letter has no date, so this is only a hint.', ['MORONI 9:9', 'MORONI 9:24', 'MORMON 2:29']),
 'onihah': ('weak', 'Waters come up in place of Onihah, Mocum, and Jerusalem. That may mean low ground or a shared area, and if this Jerusalem is the Lamanite city, the area would be the land of Nephi. The verse groups the cities by how they were destroyed, so this is only a hint.', ['3 NEPHI 9:7', 'ALMA 21:1', 'ALMA 21:2']),
 'mocum': ('weak', 'Waters come up in place of Onihah, Mocum, and Jerusalem. That may mean low ground or a shared area, and if this Jerusalem is the Lamanite city, the area would be the land of Nephi. The verse groups the cities by how they were destroyed, so this is only a hint.', ['3 NEPHI 9:7', 'ALMA 21:1', 'ALMA 21:2']),
 'laman_c': ('weak', 'Only its name offers a hint. The Nephites named a city “after the name of him who first possessed them,” and a city named Laman sounds Lamanite, but no verse says who founded it or where.', ['3 NEPHI 9:10', 'ALMA 8:7']),
 'gilgal_c': ('none', _BY_KIND + ' The valley of Gilgal in Ether is a Jaredite place, and nothing ties the two together.', ['3 NEPHI 9:6']),
 'gadiandi': ('none', _BY_KIND, ['3 NEPHI 9:8']), 'gadiomnah': ('none', _BY_KIND, ['3 NEPHI 9:8']), 'gimgimno': ('none', _BY_KIND, ['3 NEPHI 9:8']),
 'jacob_c': ('none', _BY_KIND + ' King Jacob’s people lived in a different city, Jacobugath.', ['3 NEPHI 9:8', '3 NEPHI 9:9']),
 'josh': ('none', _BY_KIND, ['3 NEPHI 9:10']), 'gad': ('none', _BY_KIND, ['3 NEPHI 9:10']), 'kishkumen_c': ('none', _BY_KIND, ['3 NEPHI 9:10']),
 'zerin': ('none', 'One verse names this mountain, which the brother of Jared told to move. It does not say whether that happened before or after the Jaredites crossed the ocean.', ['ETHER 12:30']),
}

# How each place is drawn.  city = ball; land = region only (no ball); hill, valley, place = small marker;
# water = sea/lake/river label; feature = strip/neck/wilderness label; macro = land northward/southward,
# named in large faded type arched across that half of the map.
MARK = {
 'city': ['sherrizah','lib_city','lemuel_c','shimnilom','city_beyond','moronihah_c','gilgal_c','onihah','mocum','gadiandi','gadiomnah','jacob_c','gimgimno','laman_c','josh','gad','kishkumen_c','zarahemla','nephi','bountiful','desolation','gideon','manti','moroni_c','nephihah','lehi_c','morianton','omner','gid',
          'mulek_c','aaron','ammonihah','noah_l','judea','antiparah','cumeni','zeezrom','jeru_l','jashon','shem','angola','boaz',
          'jordan','teancum_c','jeru_ow','jacobugath'],
 'land': ['heth','nehor','melek','jershon','antionum','sidom','minon','shilom','shemlon','helam','amulon','ishmael','middoni','antum','joshua',
          'david','moron','mormon','siron'],
 'hill': ['hill_onidah','zerin','shelem','ephraim','antipas','hill_manti','amnihu','hill_shilom','shim','cumorah','comnor','riplah'],
 'valley': ['gilgal_v','antipas_v','valley_w','valley_e','valley_alma','nimrod','shurr','corihor','lemuel_ow'],
 'place': ['garden_nephi','moriantum','inheritance','tower','lib_shore','heshlon','zeniff_camp','back_pass','ani_anti','midian','onidah','plains_mb','plains_nephihah','hagoth','mulek_landing','promised','ablom','ogath','agosh','moriancumer','jar_landing','shazer','nahom','bounty_ow','jar_east_shore'],
 'water': ['sebus','river_laman','sea_north','sea_south','sidon','sidon_head','east_sea','west_sea','ripliancum','irreantum','redsea','many_waters'],
 'feature': ['melek_wild','manti_wild','mulek_wild','strip','neck','hermounts','east_wild','south_wild','bones_land','akish'],
 'macro': ['land_north','land_south'],
}

# Coastline of the schematic landmass (clockwise from the north-west).
COAST = [(205,95),(250,62),(305,58),(350,40),(420,34),(470,48),(530,38),(600,46),(660,40),(720,62),(770,70),(812,100),
         (835,150),(828,195),(848,232),(840,280),(818,318),(822,350),(790,385),(745,400),(700,418),(650,432),(612,453),
         (578,470),(556,490),(546,510),(588,527),(668,530),(720,524),(780,540),(838,552),(868,585),
         (872,630),(858,668),(870,712),(884,760),(876,800),(890,848),(880,895),(866,940),(872,990),(850,1040),(826,1090),(790,1120),(745,1150),
         (690,1162),(620,1158),(560,1172),(490,1166),(420,1174),(350,1160),(290,1162),(235,1140),(190,1118),
         (160,1090),(140,1050),(150,1008),(124,970),(110,930),(122,880),(118,830),(132,780),(128,730),(150,690),(162,646),(180,610),(206,578),
         (250,560),(300,548),(350,535),(408,526),(454,510),(448,490),(436,470),
         (412,452),(370,440),(330,425),(280,412),(240,388),(205,350),(188,310),(198,268),(178,230),(176,180),(188,135)]
NECK_Y = 484

# The river Sidon: head in the south at the strip, running north past Zarahemla (west bank) and Gideon (east bank).
# The text never says where it ends, so the last points are drawn fading.
SIDON = [(466,952),(474,905),(483,860),(500,792),(512,722),(526,652),(545,592),(562,560)]
# The narrow strip of wilderness, sea to sea (Alma 22:27).
STRIP = [(112,958),(240,950),(360,940),(466,948),(580,952),(700,942),(800,930),(878,936)]
# Fortified line across Bountiful (Helaman 4:7), and the Bountiful-Desolation line (Alma 22:32).
LINES = [
 dict(id='line_bd', label='Bountiful–Desolation line (1½ days, Alma 22:32)', pts=[(446,484),(562,484)], refs=['ALMA 22:32']),
 dict(id='line_hel4', label='Fortified line (1 day, Helaman 4:7)', pts=[(454,511),(546,511)], refs=['HELAMAN 4:7']),
]

# The very rough scale. The text never gives a distance, only a few travel times. TRIPS lists every trip with a day count
# and both ends on the map (the lost party's forty days in Mosiah 7:4 do not count). PACE is the one outside number on
# the site: miles walked in a day, as (low, middle, high). Trails wind, so WIND divides them into straight-line miles.
# analyze.py compares the miles with the spacing on the map.
TRIPS = [
 dict(who='family', days=21, path=['mormon', 'helam', 'valley_alma', 'zarahemla'], t='Alma’s People, Mormon to Zarahemla', d='21 days: eight to Helam, one to the valley of Alma, and twelve more to Zarahemla, with women, children, and flocks.', v=['MOSIAH 23:1', 'MOSIAH 23:3', 'MOSIAH 24:20', 'MOSIAH 24:22', 'MOSIAH 24:25']),
 dict(who='one', days=3, path=['melek', 'ammonihah'], t='Alma, Melek to Ammonihah', d='Three days for one man on foot.', v=['ALMA 8:6']),
 dict(who='one', days=1.5, path=[(446, 484), (562, 484)], t='Across the Narrow Neck', d='A day and a half “for a Nephite.” Helaman 4:7 gives one day for what may be a different line nearby.', v=['ALMA 22:32', 'HELAMAN 4:7']),
]
PACE = {'family': (8, 11, 15), 'one': (18, 24, 30)}
WIND = 1.25

# Regions drawn as soft blobs. members = node ids or explicit points. link = node whose verses the region opens.
REGIONS = [
 dict(id='r_zar', label='Land of Zarahemla', link='zarahemla', members=['zarahemla','sidom','minon',(440,660),(520,780)], pad=34, lxy=(400,845)),
 dict(id='r_gideon', label='Gideon', link='gideon', members=['gideon','amnihu'], pad=28),
 dict(id='r_melek', label='Melek', link='melek', members=['melek'], pad=34),
 dict(id='r_ammonihah', label='Ammonihah', link='ammonihah', members=['ammonihah'], pad=26),
 dict(id='r_noah', label='Noah', link='noah_l', members=['noah_l'], pad=22),
 dict(id='r_sidom', label='', link='sidom', members=['sidom'], pad=18),
 dict(id='r_manti', label='Manti', link='manti', members=['manti'], pad=28),
 dict(id='r_hermounts', label='Hermounts', link='hermounts', members=['hermounts'], pad=36, wild=True),
 dict(id='r_south_wild', label='South wilderness', link='south_wild', members=['south_wild',(515,940),(615,952)], pad=22, wild=True),
 dict(id='r_east_wild', label='East wilderness', link='east_wild', members=['east_wild','morianton','lehi_c','moroni_c','nephihah',(790,770)], pad=24, wild=True),
 # Smaller stretches of wilderness that one story passes through (Alma 8:3, 58:13-18, and 52:22).
 dict(id='r_melek_wild', label='Wilderness west of Melek', link='melek_wild', members=[(292,770),(276,800),(284,822)], pad=24, wild=True),
 dict(id='r_manti_wild', label='Wilderness near Manti', link='manti_wild', members=['manti_wild',(376,922),(404,934)], pad=16, wild=True),
 dict(id='r_bountiful', label='Land Bountiful', link='bountiful', members=[(470,512),(535,515),(700,540),(820,575),(260,575),(380,535),(680,575)], pad=16),
 dict(id='r_desolation', label='Land Desolation', link='desolation', members=['desolation','teancum_c',(450,430),(500,402),(650,408)], pad=18),
 dict(id='r_jershon', label='Jershon', link='jershon', members=['jershon',(725,622),(842,640),(848,718),(752,778)], pad=24),
 dict(id='r_mulek_wild', label='Wilderness west of Mulek', link='mulek_wild', members=['mulek_wild',(784,632),(798,626)], pad=17, wild=True),
 # Alma 31:3 (year 17): Antionum borders the Lamanite-held wilderness to its south. In year 20 Moroni clears it and builds
 # the cities of Moroni and Nephihah there (Alma 50:7-14), so only the Alma era draws Antionum reaching that wilderness.
 dict(id='r_antionum', label='Antionum', link='antionum', members=['antionum',(840,862),(765,826)], pad=28,
      era_members={'alma': ['antionum', (765, 826), (840, 862), (826, 900), (775, 906)]}),
 dict(id='r_sw', label='South-west frontier', link='judea', members=['judea','antiparah','cumeni','zeezrom'], pad=26),
 dict(id='r_nephi_land', label='Land of Nephi', link='nephi', members=[(180,1000),(400,985),(600,980),(840,985),(820,1100),(560,1130),(260,1110)], pad=14, lxy=(742,1006)),
 dict(id='r_lehinephi', label='Lehi-Nephi & Shilom', link='nephi', members=['nephi','shilom','hill_shilom'], pad=24),
 dict(id='r_shemlon', label='Shemlon', link='shemlon', members=['shemlon'], pad=22),
 dict(id='r_mormon', label='Mormon', link='mormon', members=['mormon'], pad=20),
 dict(id='r_helam', label='Helam', link='helam', members=['helam'], pad=22),
 dict(id='r_amulon', label='Amulon', link='amulon', members=['amulon'], pad=22),
 dict(id='r_ishmael', label='Ishmael', link='ishmael', members=['ishmael'], pad=28),
 dict(id='r_middoni', label='Middoni', link='middoni', members=['middoni'], pad=24),
 dict(id='r_first', label='First inheritance', link='promised', members=['promised'], pad=30),
 dict(id='r_antum', label='Antum', link='antum', members=['shim','jashon'], pad=26),
 dict(id='r_joshua', label='Joshua', link='joshua', members=['joshua'], pad=24),
 dict(id='r_david', label='David', link='david', members=['david'], pad=22),
 dict(id='r_moron', label='Moron', link='moron', members=['moron'], pad=26),
 dict(id='r_corihor', label='Corihor', link='corihor', members=['corihor'], pad=24),
 dict(id='r_akish', label='Wilderness of Akish', link='akish', members=['akish',(322,386),(368,400)], pad=22, wild=True),
 dict(id='r_cumorah', label='Land of Cumorah', link='cumorah', members=['cumorah','ogath',(600,320)], pad=24),
]

# Land colors: (color under All Eras, shade in the era views). One color family for each overarching region:
# golds for the land northward, greens and blues for the Nephite lands southward, rusts for the land of Nephi.
# Wilderness is always the same sage with trees. The shade (0 plain, 1 lighter, 2 darker) keeps neighbors apart when one
# people holds both. analyze.py stops if two lands that touch share a color or a shade.
WILD_COLOR = '#7d8f6a'
LAND_COLOR = {
 'r_desolation': ('#d3921c', 0), 'r_moron': ('#7d4f1c', 2), 'r_antum': ('#d8bb45', 1), 'r_cumorah': ('#94701f', 2), 'r_corihor': ('#d3921c', 1),
 'r_bountiful': ('#1f8593', 2), 'r_jershon': ('#7fa9dd', 0), 'r_antionum': ('#24588f', 2),
 'r_zar': ('#44a06a', 0), 'r_gideon': ('#1c6b54', 2), 'r_melek': ('#8bb04a', 1), 'r_ammonihah': ('#1c6b54', 2), 'r_noah': ('#a4c25a', 1),
 'r_sidom': ('#1c6b54', 2), 'r_manti': ('#1c6b54', 2), 'r_sw': ('#a3aa45', 1), 'r_joshua': ('#d3921c', 0), 'r_david': ('#94701f', 2),
 'r_nephi_land': ('#dba06c', 1), 'r_lehinephi': ('#b0451c', 2), 'r_shemlon': ('#7f4b33', 0), 'r_mormon': ('#7f4b33', 0), 'r_helam': ('#b0451c', 2),
 'r_amulon': ('#7f4b33', 0), 'r_ishmael': ('#b0451c', 2), 'r_middoni': ('#7f4b33', 0), 'r_first': ('#b0451c', 0),
}
FAMILIES = [('Land northward', ['#d8bb45', '#d3921c', '#7d4f1c']), ('Nephite lands southward', ['#a4c25a', '#44a06a', '#1f8593', '#24588f']),
            ('Land of Nephi', ['#dba06c', '#b0451c', '#7f4b33']), ('Wilderness', [WILD_COLOR])]

SIDES = {'nephite':'Nephite', 'lamanite':'Lamanite', 'jaredite':'Jaredite', 'mulekite':'People of Zarahemla (Mulekites)',
         'contested':'Changing Hands', 'wild':'Wilderness / Unsettled', 'lost':'Destroyed or Abandoned'}

# Each era: which places appear, who holds what, what happens (with verses), and journeys to draw.
# M_north / M_south tint the two halves of the landmass.
ERAS = [
 dict(id='jared', label='Jaredites', when='Ether: from the tower to Coriantumr',
  show=['heth','zerin','tower','shelem','nehor','ephraim','lib_city','lib_shore','gilgal_v','heshlon','nimrod','moriancumer','jar_landing','moron','corihor','shurr','comnor','agosh','akish','jar_east_shore','ablom','ripliancum','ogath','cumorah',
        'shim','neck','land_north','land_south','many_waters','desolation','east_sea','west_sea'],
  control={'M_north':'jaredite','M_south':'wild','r_moron':'jaredite','r_corihor':'jaredite','r_cumorah':'jaredite','r_akish':'wild'},
  notes=[("Barges from the seashore at Moriancumer: 344 days on the water", ['ETHER 2:13','ETHER 6:11']),
         ("Moron, where the kings dwelt, is near the land the Nephites later called Desolation", ['ETHER 7:6']),
         ("Lib builds a great city by the narrow neck; the Jaredites keep the land southward as a wilderness for game", ['ETHER 10:20','ETHER 10:21']),
         ("Omer flees past the hill Shim and the later Nephite battlefield, then east to Ablom by the sea", ['ETHER 9:3']),
         ("Coriantumr's last war: Moron, the seashore, the wilderness of Akish, Agosh, then east to the seashore, the valley of Shurr, and the hill Comnor", ['ETHER 14:11','ETHER 14:12','ETHER 14:14','ETHER 14:15','ETHER 14:26','ETHER 14:28']),
         ("The last war ends by the waters of Ripliancum and the hill Ramah, the same hill as Cumorah", ['ETHER 15:8','ETHER 15:10','ETHER 15:11'])],
  paths=[dict(nodes=['moron','shim','cumorah','ablom'], label='Omer’s Flight',
              t='The Lord warns King Omer in a dream to leave. He takes his family past the hill Shim and the place where the Nephites later fell, then east to Ablom by the seashore.',
              refs=['ETHER 7:6', 'ETHER 9:3']),
         dict(nodes=['agosh',(400,300),(520,350),(680,362),'jar_east_shore','shurr','comnor','ripliancum'], label='Coriantumr’s Last War',
              t='Coriantumr flees before Lib to the plains of Agosh, and then before Shiz, Lib’s brother, to the eastern seashore. The war moves on through the valleys of Corihor and Shurr to the waters of Ripliancum.',
              refs=['ETHER 14:15', 'ETHER 14:16', 'ETHER 14:17', 'ETHER 14:26', 'ETHER 14:27', 'ETHER 14:28', 'ETHER 15:7', 'ETHER 15:8']),
         dict(nodes=['ripliancum','ogath','cumorah'], label='Shiz Flees to the Last Battle',
              t='After a defeat at Ripliancum, the armies of Shiz flee southward to Ogath. Coriantumr camps by the hill Ramah, the hill the Nephites call Cumorah.',
              refs=['ETHER 15:10', 'ETHER 15:11', 'MORMON 6:6'])]),
 dict(id='lehi', label='Lehi to Benjamin', when='1–2 Nephi: about 600 years before Christ (1 Nephi 10:4)',
  show=['river_laman','inheritance','jeru_ow','lemuel_ow','redsea','shazer','nahom','bounty_ow','irreantum','promised','nephi','mulek_landing','zarahemla',
        'land_north','land_south','east_sea','west_sea','neck','bones_land'],
  control={'r_first':'lamanite','r_lehinephi':'nephite','r_zar':'mulekite'},
  notes=[("Old World route: three days to a valley by a river into the Red Sea, four days south-southeast to Shazer, on to Nahom, then nearly east to Bountiful", ['1 NEPHI 2:6','1 NEPHI 2:8','1 NEPHI 16:13','1 NEPHI 16:34','1 NEPHI 17:1','1 NEPHI 17:5']),
         ("They sail many days to the promised land", ['1 NEPHI 18:23']),
         ("Nephi's party flees many days into the wilderness and names the place Nephi", ['2 NEPHI 5:5','2 NEPHI 5:7','2 NEPHI 5:8']),
         ("The Lamanites keep the land of first inheritance by the west seashore", ['ALMA 22:28']),
         ("The people of Zarahemla land in the north, then come up into the south", ['OMNI 1:15','ALMA 22:30','ALMA 22:31','HELAMAN 6:10'])],
  paths=[dict(nodes=['jeru_ow','lemuel_ow','shazer','nahom','bounty_ow'], label='Jerusalem to Bountiful',
              t='Lehi’s family leaves Jerusalem for the valley of Lemuel near the Red Sea. From there they travel by way of Shazer and Nahom, and then nearly eastward to Bountiful by the sea.',
              refs=['1 NEPHI 2:4', '1 NEPHI 2:5', '1 NEPHI 2:6', '1 NEPHI 2:14', '1 NEPHI 16:12', '1 NEPHI 16:13', '1 NEPHI 16:33', '1 NEPHI 16:34', '1 NEPHI 17:1', '1 NEPHI 17:5']),
         dict(nodes=['bounty_ow',(-20,690),(70,1010),'promised'], label='Voyage to the Promised Land',
              t='Lehi’s family sails from Bountiful for many days and lands in the promised land. The text does not trace the course, and the map does not draw it to scale.',
              refs=['1 NEPHI 18:8', '1 NEPHI 18:23'], sea=True),
         dict(nodes=['promised','nephi'], label='Nephi’s Flight',
              t='The Lord warns Nephi to leave his brothers. He and those who go with him travel many days in the wilderness to the place they call Nephi.',
              refs=['2 NEPHI 5:5', '2 NEPHI 5:7', '2 NEPHI 5:8']),
         dict(nodes=['mulek_landing',(520,484),'zarahemla'], label='Mulekites Move South',
              t='The people of Zarahemla land first in the north and come up into the south wilderness. By the time Mosiah finds them, they live in Zarahemla.',
              refs=['HELAMAN 6:10', 'ALMA 22:30', 'ALMA 22:31', 'OMNI 1:15', 'OMNI 1:16'])]),
 dict(id='mosiah', label='The Zeniff Colony', when='Omni–Mosiah',
  show=['zeniff_camp','back_pass','nephi','shilom','hill_shilom','shemlon','mormon','helam','valley_alma','amulon','zarahemla','bones_land','many_waters',
        'strip','land_north','land_south','east_sea','west_sea','neck'],
  control={'r_zar':'nephite','r_nephi_land':'lamanite','r_lehinephi':'contested','r_shemlon':'lamanite','r_mormon':'nephite',
           'r_helam':'contested','r_amulon':'lamanite'},
  notes=[("Mosiah leads his people out of Nephi through the wilderness down to Zarahemla; the two peoples unite", ['OMNI 1:12','OMNI 1:13','OMNI 1:19']),
         ("Zeniff leads a group south from Zarahemla (the text says “up”) to resettle Lehi-Nephi and Shilom, later under Lamanite tribute", ['MOSIAH 9:3','MOSIAH 9:4','MOSIAH 9:6','MOSIAH 19:15']),
         ("Ammon's party wanders forty days to the hill north of Shilom", ['MOSIAH 7:4','MOSIAH 7:5']),
         ("Limhi's scouts leave Nephi to find Zarahemla, miss it, and go too far north. They find the land of bones, take it for Zarahemla, and return to Nephi", ['MOSIAH 8:7','MOSIAH 8:8','MOSIAH 21:25','MOSIAH 21:26','OMNI 1:22']),
         ("Alma flees 8 days to Helam, then 1 + 12 days to Zarahemla", ['MOSIAH 23:3','MOSIAH 24:20','MOSIAH 24:25']),
         ("Limhi's people slip round Shilom and reach Zarahemla after many days", ['MOSIAH 22:11','MOSIAH 22:13'])],
  paths=[dict(nodes=['nephi','zarahemla'], label='Mosiah’s Exodus',
              t='The Lord warns the first King Mosiah to leave the land of Nephi. He leads those who will listen down to the land of Zarahemla.',
              refs=['OMNI 1:12', 'OMNI 1:13']),
         dict(nodes=['mormon','helam','valley_alma','zarahemla'], label='Alma’s People, 21 Days',
              t='Alma’s people flee King Noah’s army for eight days and settle in Helam. Later they escape the Lamanites there, camp one day out in the valley of Alma, and reach Zarahemla twelve days after that.',
              refs=['MOSIAH 23:1', 'MOSIAH 23:3', 'MOSIAH 23:19', 'MOSIAH 24:20', 'MOSIAH 24:25']),
         dict(nodes=['zarahemla','hill_shilom'], label='Ammon’s Forty Lost Days',
              t='Ammon leads a small company of strong men from Zarahemla to learn what became of Zeniff’s people. They do not know the way, and they wander forty days before they reach a hill north of Shilom.',
              refs=['MOSIAH 7:2', 'MOSIAH 7:3', 'MOSIAH 7:4', 'MOSIAH 7:5']),
         dict(nodes=['zarahemla',(398,915),'zeniff_camp','nephi'], label='Zeniff Goes South to Nephi',
              t='Zeniff leads a second group from Zarahemla to take back the land of Nephi. After many days they camp where the first group fell, and Zeniff goes into the city to meet the king.',
              refs=['MOSIAH 9:2', 'MOSIAH 9:3', 'MOSIAH 9:4', 'MOSIAH 9:5', 'MOSIAH 9:6']),
         dict(nodes=['nephi',(690,900),(690,640),(520,515),(520,470),'bones_land'], label='Limhi’s Scouts Miss Zarahemla',
              t='King Limhi sends a few men to find Zarahemla. They get lost, never find it, and come upon a land covered with bones and ruins before they turn back.',
              refs=['MOSIAH 8:8', 'MOSIAH 21:25', 'MOSIAH 21:26'], dashed=True)]),
 dict(id='alma', label='Judges: Early Years', when='Judges, years 1–19 (Alma 1–45)',
  show=['aaron','hill_onidah','sebus','ani_anti','midian','lemuel_c','shimnilom','hill_manti','melek_wild','valley_w','valley_e','zarahemla','sidon','sidon_head','gideon','amnihu','minon','hermounts','melek','ammonihah','noah_l','sidom','manti',
        'south_wild','riplah','siron','strip','jershon','antionum','bountiful','desolation','east_wild','nephi','ishmael','middoni','jeru_l',
        'mormon','shilom','shemlon','helam','amulon','east_sea','west_sea','land_north','land_south','neck','bones_land'],
  control={'r_zar':'nephite','r_gideon':'nephite','r_melek':'nephite','r_ammonihah':'lost','r_noah':'nephite','r_sidom':'nephite',
           'r_manti':'nephite','r_bountiful':'nephite','r_jershon':'nephite','r_antionum':'contested','r_east_wild':'lamanite',
           'r_south_wild':'lamanite','r_hermounts':'wild','r_melek_wild':'wild','r_nephi_land':'lamanite','r_lehinephi':'lamanite','r_ishmael':'lamanite',
           'r_middoni':'lamanite','r_shemlon':'lamanite','r_mormon':'lamanite','r_helam':'lamanite','r_amulon':'lamanite',
           'r_desolation':'wild','M_north':'wild'},
  lost=['ammonihah'],
  notes=[("Amlicites at the hill Amnihu east of the Sidon; Lamanites in Minon; the enemy flees west and north to Hermounts", ['ALMA 2:15','ALMA 2:24','ALMA 2:37']),
         ("Alma's circuit: Gideon, Zarahemla, Melek, three days north to Ammonihah, then Sidom", ['ALMA 6:7','ALMA 8:3','ALMA 8:6','ALMA 15:1']),
         ("The Lamanites destroy Ammonihah; the raiders cross the Sidon beyond Manti", ['ALMA 16:2','ALMA 16:6','ALMA 16:7']),
         ("The sons of Mosiah among the Lamanites: Ishmael, Middoni, Nephi", ['ALMA 17:19','ALMA 20:2','ALMA 22:1']),
         ("The king's proclamation lays out the strip, Bountiful, Desolation, and the neck", ['ALMA 22:27','ALMA 22:31','ALMA 22:32']),
         ("The Nephites give the Ammonites Jershon; the Zoramites gather in Antionum", ['ALMA 27:22','ALMA 27:26','ALMA 31:3']),
         ("Zerahemnah marches round by the head of the Sidon, past the hill Riplah, and crosses the river toward Manti", ['ALMA 43:22','ALMA 43:31','ALMA 43:35'])],
  paths=[dict(nodes=['zarahemla','melek','ammonihah','sidom','zarahemla'], label='Alma’s Mission',
              t='Alma preaches in Melek and then in Ammonihah, three days’ journey away. He and Amulek leave for Sidom and return to Zarahemla.',
              refs=['ALMA 8:1', 'ALMA 8:3', 'ALMA 8:6', 'ALMA 15:1', 'ALMA 15:18']),
         dict(nodes=['nephi','strip','jershon'], label='Ammonites to Jershon',
              t='The Lamanites whom Ammon and his brothers converted leave the land of Nephi and cross the wilderness. The Nephites give them the land of Jershon.',
              refs=['ALMA 27:14', 'ALMA 27:22', 'ALMA 27:26']),
         dict(nodes=['antionum','south_wild','riplah','valley_e','manti'], label='Zerahemnah’s March',
              t='Zerahemnah’s army leaves Antionum and circles through the wilderness by the head of the river Sidon, hoping to surprise Manti. Moroni’s men wait by the hill Riplah and surround them.',
              refs=['ALMA 43:22', 'ALMA 43:24', 'ALMA 43:31', 'ALMA 43:32', 'ALMA 43:35'])]),
 dict(id='moroni', label='Judges: War Years', when='Judges, years 19–35 (Alma 46–62)',
  show=['onidah','antipas','antipas_v','valley_e','manti_wild','plains_mb','mulek_wild','plains_nephihah','city_beyond','zarahemla','sidon','sidon_head','gideon','melek','ammonihah','noah_l','manti','strip','jershon','antionum','bountiful',
        'desolation','neck','east_wild','moroni_c','nephihah','lehi_c','morianton','omner','gid','mulek_c','aaron','judea','antiparah',
        'cumeni','zeezrom','nephi','east_sea','west_sea','land_north','land_south','many_waters'],
  control={'r_zar':'nephite','r_gideon':'nephite','r_melek':'nephite','r_ammonihah':'nephite','r_noah':'nephite','r_manti':'contested',
           'r_bountiful':'nephite','r_desolation':'nephite','r_jershon':'nephite','r_antionum':'lamanite','r_east_wild':'contested',
           'r_manti_wild':'wild','r_mulek_wild':'wild',
           'r_sw':'contested','r_nephi_land':'lamanite','r_lehinephi':'lamanite'},
  notes=[("Moroni clears the east wilderness and founds Moroni, Nephihah, and Lehi; a fortified line from the west sea by the head of the Sidon", ['ALMA 50:7','ALMA 50:11','ALMA 50:13','ALMA 50:15']),
         ("Morianton's people head north and the Nephites stop them at the narrow pass", ['ALMA 50:29','ALMA 50:34']),
         ("Amalickiah takes the coastal cities and the Nephites stop him at Bountiful", ['ALMA 51:23','ALMA 51:26','ALMA 51:28','ALMA 51:32']),
         ("In the south-west, the Nephites lose Manti, Zeezrom, Cumeni, and Antiparah, then Helaman retakes them", ['ALMA 56:14','ALMA 58:28','ALMA 58:31']),
         ("Nephihah: 51:25 says Amalickiah avoided it, 51:26 lists it as taken, yet it holds refugees and stays Nephite until Alma 59 (see the Nephihah test on the Tests tab)", ['ALMA 51:25','ALMA 51:26','ALMA 59:5','ALMA 59:9','ALMA 59:11']),
         ("Moroni goes from Gideon down to Zarahemla, then to Nephihah, Lehi, and the land of Moroni", ['ALMA 62:7','ALMA 62:18','ALMA 62:30','ALMA 62:32'])],
  paths=[dict(nodes=['moroni_c','lehi_c','morianton','omner','gid','mulek_c','bountiful'], label='Amalickiah’s Sweep',
              t='Amalickiah’s army takes the city of Moroni and then city after city up the east coast. Teancum stops him at the borders of Bountiful.',
              refs=['ALMA 51:22', 'ALMA 51:23', 'ALMA 51:26', 'ALMA 51:28', 'ALMA 51:29', 'ALMA 51:30']),
         dict(nodes=['morianton',(700,590),(520,500),'desolation'], label='Morianton’s Flight',
              t='Morianton leads his people toward the land northward. Moroni’s army heads them off by the narrow pass, at the borders of Desolation.',
              refs=['ALMA 50:29', 'ALMA 50:33', 'ALMA 50:34']),
         dict(nodes=['gideon','zarahemla','nephihah','lehi_c','moroni_c'], label='Moroni’s Return',
              t='Moroni joins Pahoran in Gideon and retakes Zarahemla. He then recovers Nephihah and drives the Lamanites from Lehi to the land of Moroni.',
              refs=['ALMA 62:6', 'ALMA 62:7', 'ALMA 62:18', 'ALMA 62:30', 'ALMA 62:32'])]),
 dict(id='helaman', label='Judges to Christ', when='Judges, year 36 (Alma 63), to 34 years after the sign of Christ',
  show=['nephi','gideon','garden_nephi','sea_north','sea_south','moronihah_c','gilgal_c','onihah','mocum','gadiandi','gadiomnah','jacob_c','gimgimno','laman_c','josh','gad','kishkumen_c','zarahemla','sidon','bountiful','desolation','neck','hagoth','land_north','land_south','many_waters','moroni_c','jeru_l',
        'mormon','gid','mulek_c','east_sea','west_sea','jacobugath','strip'],
  control={'M_north':'nephite','r_zar':'contested','r_bountiful':'nephite','r_desolation':'nephite','r_nephi_land':'lamanite',
           'r_east_wild':'contested'},
  notes=[("Hagoth's ships sail north from the neck; thousands move to the land northward", ['ALMA 63:4','ALMA 63:5','ALMA 63:6']),
         ("Migrants reach large bodies of water and build in cement; people ship timber north", ['HELAMAN 3:3','HELAMAN 3:4','HELAMAN 3:7','HELAMAN 3:10']),
         ("Coriantumr takes Zarahemla and marches toward Bountiful, but the Nephites cut him off", ['HELAMAN 1:20','HELAMAN 1:23','HELAMAN 1:29']),
         ("The Lamanites take Zarahemla; the Nephites hold a one-day line across Bountiful, later regaining half their lands", ['HELAMAN 4:5','HELAMAN 4:7','HELAMAN 4:10']),
         ("Lachoneus gathers everyone between Zarahemla and the Bountiful–Desolation line", ['3 NEPHI 3:23','3 NEPHI 3:24']),
         ("Destruction: Zarahemla burns, Moroni sinks into the sea, waters cover Jerusalem, and Jacobugath burns", ['3 NEPHI 8:8','3 NEPHI 8:9','3 NEPHI 9:7','3 NEPHI 9:9']),
         ("The multitude gathers at the temple in Bountiful", ['3 NEPHI 11:1'])],
  paths=[dict(nodes=['zarahemla','bountiful'], label='Coriantumr’s March, Stopped',
              t='Coriantumr, a Nephite dissenter who leads a Lamanite army, takes Zarahemla and marches toward Bountiful. A Nephite army heads him off before he gets there and turns him back.',
              refs=['HELAMAN 1:15', 'HELAMAN 1:23', 'HELAMAN 1:28', 'HELAMAN 1:29']),
         dict(nodes=['zarahemla','neck','many_waters'], label='Migration North',
              t='Thousands of Nephites leave the land of Zarahemla for the land northward, some of them traveling as far as a land of large bodies of water.',
              refs=['ALMA 63:4', 'HELAMAN 3:3', 'HELAMAN 3:4']),
         dict(nodes=['hagoth',(330,486),(150,400),(118,225)], label='Hagoth’s Ships Sail North',
              t='Hagoth builds a large ship near the narrow neck and launches it into the west sea. Many Nephites board it and sail northward.',
              refs=['ALMA 63:5', 'ALMA 63:6'], sea=True)],
  lost=['moroni_c','jeru_l','zarahemla','jacobugath']),
 dict(id='mormon', label='Mormon and Moroni', when='322–385 years after Christ (Mormon 1–6)',
  show=['sherrizah','moriantum','zarahemla','sidon','angola','david','joshua','jashon','shim','antum','shem','neck','desolation','teancum_c','boaz','jordan',
        'cumorah','many_waters','land_north','land_south','east_sea','west_sea','bountiful'],
  control={'M_north':'nephite','M_south':'lamanite','r_antum':'nephite','r_desolation':'contested','r_cumorah':'nephite',
           'r_joshua':'contested','r_david':'contested','r_zar':'lamanite','r_bountiful':'lamanite'},
  notes=[("Mormon's father carries him south to Zarahemla at eleven; war by the waters of Sidon", ['MORMON 1:6','MORMON 1:10']),
         ("Retreat toward the north countries: Angola, David, Joshua by the west seashore", ['MORMON 2:3','MORMON 2:4','MORMON 2:5','MORMON 2:6']),
         ("Jashon, near Ammaron's hill, then northward to Shem", ['MORMON 2:16','MORMON 2:17','MORMON 2:20']),
         ("Treaty: the Nephites get the land northward up to the narrow passage, the Lamanites the land southward", ['MORMON 2:29']),
         ("Stand at Desolation by the pass, and Teancum by the seashore", ['MORMON 3:5','MORMON 4:3']),
         ("Boaz; Mormon takes the records from Shim; Jordan", ['MORMON 4:20','MORMON 4:23','MORMON 5:3']),
         ("The last gathering at Cumorah, a land of many waters", ['MORMON 6:2','MORMON 6:4','MORMON 6:6'])],
  paths=[dict(nodes=['zarahemla','angola','david','joshua'], label='Retreat North',
              t='Mormon’s army falls back before the Lamanites. The Lamanites drive them out of Angola and David, and they gather in Joshua by the west seashore.',
              refs=['MORMON 2:3', 'MORMON 2:4', 'MORMON 2:5', 'MORMON 2:6']),
         dict(nodes=['jashon','shem'], label='Driven Northward',
              t='The Nephites flee to Jashon, and in the same year the Lamanites drive them northward to Shem.',
              refs=['MORMON 2:16', 'MORMON 2:20']),
         dict(nodes=['desolation','boaz','jordan','cumorah'], label='Final Retreat',
              t='After the fall of Desolation, the Nephites flee to Boaz and then to Jordan. They later gather at Cumorah for the last battle.',
              refs=['MORMON 4:19', 'MORMON 4:20', 'MORMON 4:22', 'MORMON 5:3', 'MORMON 5:7', 'MORMON 6:2', 'MORMON 6:4'])]),
]
