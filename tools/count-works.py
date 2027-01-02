#!/usr/bin/env python3
"""Count the works from the index and write the same numbers into the pages.

Run from the site root after any batch that adds or removes work pages:
    python3 tools/count-works.py

It counts the work pages in each section, then rewrites every "<n> works"
figure on the site so no page carries a hand-typed total.
"""
import glob, os, re

SECTIONS = {'commercial/p': 'commercial', 'digital/p': 'digital',
            'advertising/p': 'advertising', 'original/p': 'original'}
counts = {name: len(glob.glob(d + '/*.html')) for d, name in SECTIONS.items()}
# works that live only in the root /p/ (graphics pieces, for example) count too
sec_slugs = set()
for d in SECTIONS:
    sec_slugs.update(os.path.basename(f)[:-5] for f in glob.glob(d + '/*.html'))
root_only = [f for f in glob.glob('p/*.html') if os.path.basename(f)[:-5] not in sec_slugs]
total = sum(counts.values()) + len(root_only)
print('root-only works:', len(root_only))
print('section counts:', counts, 'total:', total)

# old hand-typed figures -> the number that is true now
MAP = {'5099': total, '5106': total, '5111': total, '1771': total, '1769': total,
       '1142': counts['advertising'], '1187': counts['commercial'],
       '378': counts['advertising'], '713': counts['commercial'],
       '680': counts['digital']}

changed = 0
for f in glob.glob('**/*.html', recursive=True):
    h = open(f, encoding='utf-8').read()
    o = h
    for old, new in MAP.items():
        h = re.sub(r'\b%s(?= works?\b|\s*works)' % old, str(new), h)
        h = re.sub(r'(&middot; )%s( works)' % old, r'\g<1>%s\g<2>' % new, h)
    if h != o:
        open(f, 'w', encoding='utf-8').write(h)
        changed += 1
print('files updated:', changed)
