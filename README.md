# Golden Plates Atlas

People, places, and timelines of the Book of Mormon

The site at `goldenplatesatlas.com` (`docs/index.html`) has six tabs: Overview, Map, Timeline, People, Tests, and About. The Map tab embeds `docs/map/` (the approximate map, connections diagram, and a list of all locations, by name or by region, with every verse that names each one). Data lives in `docs/data/`: `geo_out.json` (built by `scripts/analyze.py`) and `consistency.json` (built by `scripts/build_consistency.py`). The old `/bom/geography/` and `/bom/consistency/` addresses redirect to the matching tab.

A study of every direction, distance, and place reference in the Book of Mormon, linked into one graph and tested for internal contradictions. The study is built from the text in `data/bom.txt`, with no outside maps or commentary, and no mapping onto real-world places. The map’s very rough scale bar assumes a walking speed. The site’s Lifespans view draws on outside actuarial, longevity, and fertility sources and states the assumptions it adds; the About tab lists them.

## Result

- 135 places and 257 links between them, each linked to its verses. The text states 139 of the links outright; the rest follow from the story. The map draws 120 places, four of them with hollow markers because the text gives only their region. The other 15, such as most of the cities destroyed in 3 Nephi 9, appear in the All Locations list.
- Every place reference comes from a full reading of every chapter of the book (all 239), not from word searches. Place links inside verse text follow that reading (`scripts/align_links.py`). A second, independent reader checked the links and samples of the verse tags. For the Old World, the site's geography covers only Lehi's journey and the Mulekite journey; places named only in Isaiah, the Exodus, or prophecy of the New Jerusalem get no place on the site.
- No direction loops: 30 north-south and 23 east-west links fit together, and the hand-placed map satisfies all of them.
- In 84 verses someone travels "up" or "down" to or from a named place. Among them, travel toward the land of Nephi is "up" and travel toward Zarahemla, Jershon, and Desolation is "down," with one local exception (Mosiah 7:6, down from a hill into the land of Nephi).
- The text gives very few numeric travel times, and only one pair of places gets two different numbers.
- 27 entries: 20 consistent, 1 minor tension (the width of the neck), 1 open tension (Nephihah), and 5 observations.
  - Tension: Nephihah. Alma 51:25 says Amalickiah would not attack it, 51:26 lists it among cities he took, and Alma 59 has it still Nephite until it falls in the thirtieth year.
  - Minor: the neck's width, a day and a half (Alma 22:32) versus a day (Helaman 4:7), possibly two different lines.

The text gives few absolute directions and very few numbers, so passing means the project found no contradiction, not that the geography is unique.

## Map Tab

The map view draws lands as soft colored regions with cities as balls inside them, trees on every wilderness, blue shapes for lakes and springs, the river Sidon, the east and west seas, the narrow strip of wilderness, and the narrow neck. The names of the land northward and the land southward arch across their whole halves in large faded type, and selecting one outlines that half. A clickable scale bar gives a very rough idea of distance; `analyze.py` works it out from the three trips that have a day count and both ends on the map (`TRIPS`, `PACE`, and `WIND` in `scripts/map_data.py`). Places are hand-placed in `scripts/map_data.py`; `analyze.py` checks that every stated north/south/east/west relation holds on the map and that every place sits on land. Where people go from one place to another and the text does not suggest a long trip, the map keeps the two places near each other. The text gives no borders, so regions are soft areas around their places, and the spacing is uneven.

A timeline with seven stops (Jaredites, Lehi to Benjamin, The Zeniff Colony, Judges: Early Years, Judges: War Years, Judges to Christ, and Mormon and Moroni) shows only the places each era names, colors regions by who holds them, and draws that era's journeys. Picking a journey opens what happens, the places along the way, and its verses (`paths` in `scripts/map_data.py`).

## Site Layout

`docs/index.html` is the whole site: Overview (headline findings), Tests (geography tests carry a "G" prefix, such as GX7), Map (an embedded `docs/map/index.html` with the approximate map and eras, the connections diagram, and all locations), Timeline (five views behind a toggle: Events, Leaders, Peoples, and Books, each filterable by era, and Judge Years, which plots every judge-year date in reading order), People (lineages, one family at a time with a picker and name search, drawn as family trees; record keepers; writers and speakers, a chart in book order with a row for each person, which assigns every passage to the person whose words it gives and marks each speech; and every individual, with the verses that name or imply each one), and About (sources, method, limits, and a link to contribute). The three header cards link to Tests, the Map, and People. To view locally, serve a folder that contains `docs` as `bom` (for example, `mkdir -p /tmp/site && ln -s "$PWD/docs" /tmp/site/bom && cd /tmp/site && python3 -m http.server`) and open `/bom/`.

## Rebuilding

Run from the repo root:

    python3 scripts/analyze.py      # reads data/parsed.json and scripts/geo_data.py, writes data/geo_out.json and docs/data/geo_out.json

- `scripts/geo_data.py`: places, links, and up/down verses, with verse references (edit here).
- `FORMS` in `scripts/geo_data.py`: for each name the text gives to more than one kind of place, such as the land and the city of Bountiful, the hand-read verses for each kind. The build stops if a listed verse lacks the word or does not refer to the place.
- `SAME_NAME` in `scripts/geo_data.py`: notes for different places that share a name, such as the city of Mulek and the land northward. Each note links to the other place, and the build stops if the other place has no note that links back.
- `data/geo_audit.json`: the hand-read verse index: every verse that names or points to each place, and the verses that say where it is or that someone travels to or from it.
- `scripts/geo_tests.py`: the consistency test write-ups.
- `scripts/parse.py`, `geo_extract.py`, `geo_show.py`, `v.py`: parsing, candidate extraction, and verse lookup (`python3 scripts/v.py "ALMA 22:27-34"`).
- `data/bom.txt`, `data/parsed.json`: the text and its parsed form.

## Consistency Tests, Timeline, and Lineages

The non-geography half of the site: tests of dates, names, storylines, prophecies, and the original book headings, plus the timelines and every family line the text states, using the same text-only rule.

- 60 entries: 49 consistent, 7 noteworthy (4 differences a closer reading explains, 2 fits within narrow limits, and the long lifespans in the small plates), 1 minor tension (Shiblon/Shiblom), 1 open tension (lifespans past 110 in 4 Nephi), and 2 observations. Nephihah and the hill Ramah are covered by the geography tests.

Every entry gets one of five verdicts: Consistent, Noteworthy (agrees, with a wrinkle), Minor Tension, Open Tension, or Observation (a remark about the text, not a test).
- The build checks every cited verse, every quotation, every key word, every written sum, every lineage link, the map's directions, and the order of all 164 judge-year markers. It stops with an error if one of them fails.

Rebuild from the repo root:

    python3 -I scripts/build_people.py        # writes docs/data/people.json, text.json, links.json, names.json
    python3 -I scripts/analyze.py             # the geography, as above
    python3 -I scripts/build_consistency.py   # reads data/parsed.json, data/headings.json; writes docs/data/consistency.json
    python3 -I scripts/check_quotes.py        # run last: checks every quotation against the text

- `scripts/cons_tests.py`: test write-ups and verse citations (edit here).
- `scripts/cons_timeline.py`: timeline events and the Jaredite generation list.
- `scripts/cons_lineages.py`: every family line the text states, plus sibling ties, drawn as family trees on the People tab.
- `scripts/cons_storyline.py`: the book spans and flashbacks for the Books view.
- `scripts/cons_people.py` and `scripts/build_people.py`: every individual, the rules that sort shared names, and the implied passages; the build writes `docs/data/people.json` and the full text in `docs/data/text.json`, which the Individuals view loads only when opened. Run `python3 scripts/build_people.py` after editing.
- `scripts/cons_leaders.py`: kings, chief judges, chief captains, and record keepers with their years, plus the peoples and the points where they split and join, for the Leaders and Peoples views.
- `scripts/cons_writers.py`: who wrote each passage, with the evidence, for the Writers and Speakers chart on the People tab. Every verse belongs to exactly one entry, and the build stops if one is missed or counted twice.
- `scripts/cons_plates.py`: the plates that hold each passage and the older plates it was taken from, for the plates layer of the same chart.
- `scripts/cons_speakers.py`: every speech or prayer of three or more verses by one person, for the speaker layer of the same chart. The build stops if two speeches overlap.
- `data/headings.json`: the original book and section headings (not the modern chapter summaries).
