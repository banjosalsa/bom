# Book of Mormon geography web

A study of every direction, distance, and place reference in the Book of Mormon, linked into one graph and tested for internal contradictions. Built only from the text in `data/bom.txt`, with no outside maps or commentary, and no mapping onto real-world places.

## Result

- 86 places and 138 curated relations, each linked to its verses.
- No direction loops: 23 north-south and 18 east-west statements are jointly satisfiable, and the hand-placed map satisfies all of them.
- "Up" is always toward Nephi (south) and "down" toward Zarahemla (north) across about 60 verses, so the usage is consistent. The text also goes "down" to the seashore in either compass direction (Alma 52:22-23, 62:32) and "up" and "down" mountains, so the words follow elevation: the land of Nephi was higher ground. The Old World usage ("up" to Jerusalem, "down" toward the Red Sea, which is south) follows elevation too. "Go up to battle" is an idiom that either side uses.
- Only twelve numeric travel times exist in the whole book; only one pair of places gets two different numbers.
- 20 tests: 18 consistent, 1 unresolved tension, 1 minor tension. Five further entries are notes on open points, not tests.
  - Tension: Nephihah. Alma 51:25 says Amalickiah would not attack it, 51:26 lists it among cities he took, and Alma 59 has it still Nephite until it falls in the thirtieth year.
  - Minor: the neck's width, a day and a half (Alma 22:32) versus a day (Helaman 4:7), possibly two different lines.

The text gives few absolute directions and very few numbers, so passing means the project found no contradiction, not that the geography is unique.

### Second-pass corrections

- Mulekite landing: no longer a tension. Alma 22:31 states the move: "they came from there up into the south wilderness".
- Limhi's scouts (Mosiah 8:8 vs 21:26): not a tension; one verse is hindsight, the other what they believed.
- Alma's route from Mormon to Zarahemla is 8 + 1 + 12 = 21 days, not 20.
- The text does not clearly count the three days in 1 Nephi 2:6 from Jerusalem; the project marks that inferred.
- Constraint map: the map had inverted its region anchors, so places without stated directions sat in the wrong half. Fixed.
- Added: Manti on the southern strip by the head of the Sidon (Alma 22:27); the Ether/Mormon route order match; the 3 Nephi destruction check; the Gideon-Manti meeting told twice.

### Third-pass additions and corrections

A fresh scan of every verse for direction, border, distance, travel-time, and up/down cues, then a check of every relation and test against its verses.

- Added places: Hill Riplah (east bank of the Sidon near Manti, Alma 43:31-35), Siron (Alma 39:3), the wilderness of Akish, and the eastern seashore of Coriantumr's last war (Ether 14).
- Added relations: the land of first inheritance on the west coast (Alma 22:28); the west sea west of Zarahemla (Alma 22:28); Bountiful running from the east sea to the west sea (Alma 22:33); Antionum bordering the southern wilderness (Alma 31:3); Judea and Antiparah by the west sea (Alma 53:22, 56:31); Shilom on the way from Nephi toward Zarahemla (Mosiah 7:5-6, 22:11); and the Ether 14 campaign (Akish, Agosh, east to the seashore, Corihor, Comnor, Ripliancum).
- New travel time: about a day of pursuit from Amnihu to the valley of Gideon (Alma 2:19-20). The total is now twelve.
- New note M5: Alma 53:6 calls Mulek, beside Bountiful, a stronghold "in the land of Nephi," while Alma 52:12 treats that front as the land of Zarahemla.
- Up/down test rewritten: the seashore verses rule out a pure compass reading, and Ether 7:5 and 14:11 do name their origins (Nehor and the wilderness of Akish).
- Corrections: the Middoni note had the direction backward (Alma 22:3 has Ammon come "up out of Middoni" to Nephi); the project now marks Lehi north of Moroni and the south wilderness south of Manti as inferred; Alma 24:1 lists Amulon and Helam together but never says they border; Gideon is east of Zarahemla, not south-east; the Nephi-Zarahemla test title now says about 21 days; two relation notes had broken quotation marks.
- More reused names in M1: Onidah, Gilgal, Laman, and Jordan.

## Approximate Map & Timeline

The map view draws lands as soft colored regions with cities as balls inside them, plus the river Sidon, the east and west seas, the narrow strip of wilderness, and the narrow neck. Places are hand-placed in `scripts/map_data.py`; `analyze.py` checks that every stated north/south/east/west relation holds on the map and that every place sits on land. The text gives no borders, so regions are soft areas around their places, and nothing is to scale.

A timeline with seven stops (Jaredites, Lehi & Nephi, Mosiah & Zeniff, Alma, Captain Moroni, Helaman to 3 Nephi, Mormon) shows only the places each era names, colors regions by who holds them, and draws that era's journeys, each with verses.

## Dashboard

`docs/index.html` plus `docs/geo_out.json`: an Overview landing page (the page title links back to it), the Connections Diagram, the Approximate Map & Timeline, Verses by Location (with a key for the direction/distance, border, and movement tags), Consistency Tests and Method. The four cards in the header link to the matching tab; the Tensions card jumps to the first tension test. To view locally: `cd docs && python3 -m http.server`. For GitHub Pages, serve from the `docs/` folder.

## Rebuilding

Run from the repo root:

    python3 scripts/analyze.py      # reads data/parsed.json and scripts/geo_data.py, writes data/ and docs/ geo_out.json

- `scripts/geo_data.py`: curated places and relations with verse references (edit here).
- `scripts/geo_tests.py`: the consistency test write-ups.
- `scripts/parse.py`, `geo_extract.py`, `geo_show.py`, `v.py`: parsing, candidate extraction, and verse lookup (`python3 scripts/v.py "ALMA 22:27-34"`).
- `data/bom.txt`, `data/parsed.json`: the text and its parsed form.
