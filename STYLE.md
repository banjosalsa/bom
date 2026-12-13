# Style Guide: Writing in Tyler's Voice

Read this before writing or publishing any text for the Book of Mormon studies (the Geography Web, the Internal Consistency and Timeline, the /bom/ landing page, Project Notes posts, and the README), or anything else written in Tyler's voice on winterton.fyi. Check every new or edited sentence against it before you commit.

## Voice

- **Project voice, not first person singular.** Never write “I searched,” “I found,” “my reading.” Use the project or the text as the subject: “The project searched every verse,” “The text gives,” “No reversal turns up.” Chat replies to Tyler are not covered; anything published is.
- **Active voice.** Name who does what: the text, the project, the narrator, or the people in the story. Write “Mormon dates the battle to 384,” not “The battle is dated to 384.” Rewrite passives such as “was checked,” “is marked,” and “were added.”
- **Plain language for a lay reader.** Avoid jargon and technical terms (no “ordinal,” “pluperfect,” “constraint,” “node,” “edge,” or “inferred relation” without a plain explanation). If a term is needed, explain it in the same sentence. Tab names and labels should tell a newcomer what they are looking at (“Connections Diagram,” not “Mind Map”; “Approximate Map and Timeline,” not “Map”).
- **State conclusions as they stand now.** Write about the work as it is, never as a history of how it got there. Do not mention first, second, or third passes, earlier reviews, earlier write-ups, corrections, “re-checked,” “no longer,” “now says,” “new in this review,” or which findings came from which session. No changelogs in the README, the Method tab, or test notes. If a reading was wrong before, just give the right reading. (Project Notes posts may announce a new site or feature, but they still describe it as it is, not the revisions behind it.)
- **Measured claims.** Say what the text shows and no more. “Consistent” means no contradiction was found, not that a story is proven. Flag estimates as estimates. Stay neutral about how the book was written.

## Punctuation and Grammar

- **Double quotation marks** for quoted words and phrases, curly in published text (“like this”). Never use single quotes as quotation marks. Apostrophes in possessives and contractions stay as they are.
- **Commas and periods go inside closing quotation marks**: “day,” “days,” or “day’s.” The same applies at the end of a sentence: the text says “up.”
- **Oxford comma** in every list of three or more: “dates, names, and storylines.” This includes lists joined by “or.”
- **Verse references** (house convention, matching both sites) use the full book name in normal case, a colon, and a hyphen for ranges: Alma 51:25-26, 3 Nephi 2:4-8, Words of Mormon 1:7.
- **Quotes from scripture** are exact. Use the project text (`data/bom.txt`) and never paraphrase inside quotation marks.

## Capitalization

- **Title case** for page titles, section headers, tab names, button labels, card titles, filter options, stat labels, and test titles: “The Count from Lehi Never Runs Backward,” “Record Keepers and Lineages.” Short articles, conjunctions, and prepositions stay lowercase unless they come first.
- Sentence case for body text, captions, and row labels inside a test.

## Before Publishing

1. Scan the changed text for “I,” “my,” “me,” passive constructions, single-quote quotations, straight double quotes in prose, punctuation outside closing quotes, missing Oxford commas, and change-history words (pass, earlier, corrected, no longer, new in).
2. Rebuild the data (`python3 -I scripts/analyze.py`, `python3 -I scripts/build_consistency.py`) so the source scripts and the published JSON match.
3. Load each changed page in a browser and check that it shows no errors.
