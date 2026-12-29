"""Show every verse that a test cites in its text, so that no cited verse is left off the card."""
import re

BOOKS = r'(?:[1-4] )?(?:Nephi|Jacob|Enos|Jarom|Omni|Words of Mormon|Mosiah|Alma|Helaman|Mormon|Ether|Moroni)'
TOKEN = re.compile(r'\b(' + BOOKS + r')(?= \d)|(?<![\d:])(\d+):(\d+)(?:-(\d+))?((?:(?:, | and )\d+(?:-\d+)?(?![\d:]))*)')
LABEL = 'Other Verses Cited Above'


def add_cited(test, verses):
    """Append one row holding the verses cited in the text of the test but shown in no row. Returns unknown references."""
    shown = set()
    for row in test.get('rows', []):
        for ref in row.get('v', []):
            book, ch, a, b = re.match(r'(.*) (\d+):(\d+)(?:-(\d+))?$', ref).groups()
            shown.update(f'{book} {ch}:{n}' for n in range(int(a), int(b or a) + 1))
    text = [test['title'], test['summary']] + test.get('detail', []) + [r['label'] for r in test.get('rows', [])] + test.get('calc', [])
    book, extra, bad = None, [], []
    for m in TOKEN.finditer(' | '.join(text)):
        if m[1]:
            book = m[1].upper()
            continue
        ch = m[2]
        if book is None:
            continue
        spans = [(m[3], m[4])] + re.findall(r'(\d+)(?:-(\d+))?', m[5])
        for a, b in spans:
            for n in range(int(a), int(b or a) + 1):
                ref = f'{book} {ch}:{n}'
                if ref not in verses:
                    bad.append(ref)
                elif ref not in shown and ref not in extra:
                    extra.append(ref)
    if extra:
        test.setdefault('rows', []).append(dict(label=LABEL, v=extra))
    return bad
