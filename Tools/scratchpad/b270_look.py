# -*- coding: utf-8 -*-
"""Batch 270: per-institution rows (short code, title, credit, public) for the requested ids and their twins."""
import io, json, os, sys
sys.path.insert(0, 'scratchpad')
import scns
scns.institution_map = lambda o=None: json.load(io.open(os.path.join('scratchpad', 'inst_map.json'), encoding='utf-8'))
import list_missing as lm
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
IDS = set(sys.argv[1:])
imap = scns.institution_map()
rows = []
for r in scns.parse_flatfile(lm.FLAT):
    c = lm.cid_of(r)
    if c in IDS:
        info = imap.get(r['institution']) or imap.get(r['institution'].lstrip('0')) or {}
        rows.append((c, r['institution'], json.dumps(info)[:120], r.get('inst_title'), r.get('credit'),
                     r.get('clock_hours'), r.get('dt_effective')))
for row in sorted(rows):
    print(*row, sep=' | ')
