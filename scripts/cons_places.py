# Words in the text that name a place on the map, for linking verses to the Map tab.
# A word that also names a person links to the place only where the people step left it unassigned
# (after "land of," "city of," and the like, or where no person fits).

TOKENS = {
    'jeru_ow': ['Jerusalem'], 'lemuel_ow': ['valley of Lemuel'], 'redsea': ['Red Sea'], 'shazer': ['Shazer'], 'nahom': ['Nahom'],
    'bounty_ow': [], 'irreantum': ['Irreantum'], 'nephi': ['Nephi', 'Lehi-Nephi'], 'shilom': ['Shilom'], 'shemlon': ['Shemlon'],
    'mormon': ['Mormon'], 'helam': ['Helam'], 'valley_alma': ['valley of Alma'], 'amulon': ['Amulon'], 'middoni': ['Middoni'],
    'ishmael': ['Ishmael'], 'zarahemla': ['Zarahemla'], 'sidon': ['Sidon'], 'gideon': ['Gideon'], 'amnihu': ['Amnihu'],
    'minon': ['Minon'], 'melek': ['Melek'], 'ammonihah': ['Ammonihah'], 'noah_l': ['Noah'], 'sidom': ['Sidom'], 'aaron': ['Aaron'],
    'manti': ['Manti'], 'riplah': ['Riplah'], 'hermounts': ['Hermounts'], 'antionum': ['Antionum'], 'jershon': ['Jershon'],
    'moroni_c': ['Moroni'], 'nephihah': ['Nephihah'], 'lehi_c': ['Lehi'], 'morianton': ['Morianton'], 'omner': ['Omner'],
    'gid': ['Gid'], 'mulek_c': ['Mulek'], 'siron': ['Siron'], 'zeezrom': ['Zeezrom'], 'cumeni': ['Cumeni'], 'antiparah': ['Antiparah'],
    'judea': ['Judea'], 'bountiful': ['Bountiful'], 'desolation': ['Desolation'], 'jacobugath': ['Jacobugath'], 'antum': ['Antum'],
    'shim': ['Shim'], 'jashon': ['Jashon'], 'shem': ['Shem'], 'angola': ['Angola'], 'david': ['David'], 'joshua': ['Joshua'],
    'teancum_c': ['Teancum'], 'boaz': ['Boaz'], 'jordan': ['Jordan'], 'cumorah': ['Cumorah', 'Ramah'], 'nimrod': ['valley of Nimrod'],
    'moriancumer': ['Moriancumer'], 'moron': ['Moron'], 'ablom': ['Ablom'], 'ripliancum': ['Ripliancum'], 'ogath': ['Ogath'],
    'corihor': ['Corihor'], 'shurr': ['Shurr'], 'comnor': ['Comnor'], 'agosh': ['Agosh'], 'akish': ['Akish'],
    # places found by the full reading
    'river_laman': ['river Laman'], 'inheritance': [], 'tower': [], 'shelem': ['mount Shelem'], 'nehor': ['land of Nehor', 'city Nehor'], 'ephraim': ['hill Ephraim'], 'lib_city': [], 'lib_shore': [], 'gilgal_v': ['valley of Gilgal'], 'heshlon': ['plains of Heshlon'], 'zeniff_camp': [], 'back_pass': ['back pass'], 'sebus': ['Sebus'], 'ani_anti': ['Ani-Anti'], 'midian': ['land of Midian'], 'lemuel_c': ['city of Lemuel'], 'shimnilom': ['Shimnilom'], 'onidah': ['Onidah'], 'antipas': ['Antipas'], 'antipas_v': [], 'hill_manti': ['hill Manti'], 'melek_wild': [], 'valley_w': ['west valley'], 'valley_e': [], 'manti_wild': [], 'plains_mb': [], 'mulek_wild': [], 'plains_nephihah': ['plains of Nephihah'], 'city_beyond': [], 'sea_north': ['sea north'], 'sea_south': ['sea south'], 'moronihah_c': ['city of Moronihah', 'city Moronihah'], 'gilgal_c': ['city of Gilgal'], 'onihah': ['city of Onihah'], 'mocum': ['city of Mocum'], 'gadiandi': ['city of Gadiandi'], 'gadiomnah': ['city of Gadiomnah'], 'jacob_c': ['city of Jacob'], 'gimgimno': ['city of Gimgimno'], 'laman_c': ['city of Laman'], 'josh': ['city of Josh'], 'gad': ['city of Gad'], 'kishkumen_c': ['city of Kishkumen'],
    'hill_onidah': ['hill Onidah'], 'garden_nephi': ['garden of Nephi'], 'sherrizah': ['tower of Sherrizah', 'Sherrizah'], 'moriantum': ['Moriantum'], 'heth': ['land of Heth'], 'zerin': ['mountain Zerin']
}
# Place words that never name a person, so "people of X" or "sons of X" still links to the place.
ALWAYS = {}

# Verse ranges for places that share a word with another place (Jerusalem, Bountiful) or with a person/region name.
LAMANITE_JERUSALEM = [('ALMA 21:1', 'ALMA 21:11'), ('ALMA 23:14', 'ALMA 24:1'), ('3 NEPHI 9:7', '3 NEPHI 9:7')]
OW_BOUNTIFUL = [('1 NEPHI 17:5', '1 NEPHI 18:23')]
# Words that are places only in some books (elsewhere they are people, places not on the map, or the Old World).
ONLY_IN = {
    'David': [('MORMON 2:5', 'MORMON 2:5')], 'Joshua': [('MORMON 2:6', 'MORMON 2:6')], 'Jordan': [('MORMON 5:3', 'MORMON 5:3')],
    'Shem': [('MORMON 4:20', 'MORMON 4:23')], 'Lehi': [('ALMA 50:15', 'ALMA 62:30'), ('HELAMAN 6:10', 'HELAMAN 6:10')],
    'Mulek': [('ALMA 51:26', 'ALMA 53:6'), ('HELAMAN 5:15', 'HELAMAN 5:15')], 'Moroni': [('ALMA 50:13', 'ALMA 62:34'), ('3 NEPHI 8:9', '3 NEPHI 9:4')],
    'Aaron': [('ALMA 8:13', 'ALMA 50:14')], 'Noah': [('ALMA 16:3', 'ALMA 49:15')], 'Gid': [('ALMA 51:26', 'ALMA 57:29')],
    'Omner': [('ALMA 51:26', 'ALMA 51:26')], 'Teancum': [('MORMON 4:3', 'MORMON 4:7')], 'Boaz': [('MORMON 4:20', 'MORMON 4:21')],
    'Corihor': [('ETHER 14:27', 'ETHER 14:28')], 'Akish': [('ETHER 14:3', 'ETHER 14:14')], 'Moron': [('ETHER 7:5', 'ETHER 14:11')],
    'Ishmael': [('ALMA 17:19', 'ALMA 25:13')], 'Helam': [('MOSIAH 23:19', 'MOSIAH 27:16')], 'Amulon': [('MOSIAH 23:31', 'MOSIAH 24:1')],
    'Mormon': [('MOSIAH 18:4', 'ALMA 21:11'), ('3 NEPHI 5:12', '3 NEPHI 5:12')], 'Antionum': [('ALMA 31:3', 'ALMA 43:22')],
    'Morianton': [('ALMA 51:26', 'ALMA 59:5')], 'Nephihah': [('ALMA 50:14', 'ALMA 62:30')], 'Zeezrom': [('ALMA 56:14', 'ALMA 56:14')],
    'Jerusalem': None, 'Ramah': [('ETHER 15:11', 'ETHER 15:11')], 'Bountiful': None,
}


def _in(i, ranges, POS):
    return any(POS[a] <= i <= POS[b] for a, b in ranges)


NEVER = {('Noah', '3 NEPHI 22:9')}  # "the waters of Noah": the Flood, not the Nephite land


def pick(tok, nids, i, POS, ctx=False, ref=None):
    """Choose the map place a word names at verse index i, or None.
    ctx: the word follows "city of", "land of", and the like, so it names a place wherever it is."""
    if (tok, ref) in NEVER:
        return None
    if tok == 'Jerusalem':
        return 'jeru_l' if _in(i, LAMANITE_JERUSALEM, POS) else 'jeru_ow'
    if tok == 'Bountiful':
        return 'bounty_ow' if _in(i, OW_BOUNTIFUL, POS) else 'bountiful'
    rng = ONLY_IN.get(tok)
    if rng and not ctx and not _in(i, rng, POS):
        return None
    return nids[0]
