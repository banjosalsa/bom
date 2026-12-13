# Book of Mormon Geography Web

**Writing style:** all reader-facing text follows [`STYLE.md`](STYLE.md). Read it before writing or publishing anything here.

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

## Approximate Map & Timeline

The map view draws lands as soft colored regions with cities as balls inside them, plus the river Sidon, the east and west seas, the narrow strip of wilderness, and the narrow neck. Places are hand-placed in `scripts/map_data.py`; `analyze.py` checks that every stated north/south/east/west relation holds on the map and that every place sits on land. The text gives no borders, so regions are soft areas around their places, and nothing is to scale.

A timeline with seven stops (Jaredites, Lehi & Nephi, Mosiah & Zeniff, Alma, Captain Moroni, Helaman to 3 Nephi, Mormon) shows only the places each era names, colors regions by who holds them, and draws that era's journeys, each with verses.

## Dashboard

`docs/geography/index.html` plus `docs/geography/geo_out.json`: an Overview landing page (the page title links back to it), the Connections Diagram, the Approximate Map & Timeline, Verses by Location (with a key for the direction/distance, border, and movement tags), Consistency Tests, and Method. The four cards in the header link to the matching tab; the Tensions card jumps to the first tension test. To view locally: `cd docs && python3 -m http.server`. GitHub Pages serves the `docs/` folder; `docs/index.html` is a small landing page linking the two sites.

## Rebuilding

Run from the repo root:

    python3 scripts/analyze.py      # reads data/parsed.json and scripts/geo_data.py, writes data/geo_out.json and docs/geography/geo_out.json

- `scripts/geo_data.py`: curated places and relations with verse references (edit here).
- `scripts/geo_tests.py`: the consistency test write-ups.
- `scripts/parse.py`, `geo_extract.py`, `geo_show.py`, `v.py`: parsing, candidate extraction, and verse lookup (`python3 scripts/v.py "ALMA 22:27-34"`).
- `data/bom.txt`, `data/parsed.json`: the text and its parsed form.

## Internal Consistency and Timeline (companion site)

`docs/consistency/` is a second site, served at `winterton.fyi/bom/consistency/` (the Geography Web is at `winterton.fyi/bom/geography/`). It tests dates, names, storylines, prophecies, and the original book headings against the text, and charts a master timeline with per-era views, using the same text-only rule.

- 61 tests: 55 consistent (including 3 explained differences and 2 that fit only within tight limits), 2 noteworthy (implied long lifespans in 4 Nephi and the small plates), 1 minor spelling issue (Shiblon/Shiblom), 2 notes, and 1 open tension (Nephihah, shared with the Geography Web).
- The build checks every cited verse, every key word, every written sum, and the order of all 164 judge-year markers.

Rebuild from the repo root:

    python3 -I scripts/build_consistency.py   # reads data/parsed.json, data/headings.json; writes docs/consistency/data.json

- `scripts/cons_tests.py`: test write-ups and verse citations (edit here).
- `scripts/cons_timeline.py`: timeline events and the Jaredite generation track.
- `scripts/cons_lineages.py`: every family line the text states, shown on the Lineages tab.
- `data/headings.json`: the original book and section headings (not the modern chapter summaries).

## Landing Page and Project Notes (blog)

`docs/index.html` is the landing page at `winterton.fyi/bom/`: an overview of both studies, with live counts read from each site's data, and the three newest posts. `docs/blog/` lists all posts.

To post, edit `docs/blog/posts.md` (the GitHub app works) and add a new post at the top:

    ## 2026-12-20 — Title of the Post

    Paragraph text, with **bold**, *italic*, [links](../consistency/#test-S10), "- " lists, and "> " quotes.

Commit the file, and the post appears on the site within a minute or two. The site needs no build step. The instructions are also at the top of `posts.md`.
