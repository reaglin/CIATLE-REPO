# -*- coding: utf-8 -*-
"""Batch 292: every flat-file row (any status, any sector) for the given ids.
    python scratchpad/cached_run.py ../scratchpad/b292/rows.py ID ..."""
import io
import json
import os
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, 'scratchpad')
import scns  # noqa: E402

want = {a.upper() for a in sys.argv[1:]}
imap = scns.institution_map()
for r in scns.parse_flatfile(os.path.join('scratchpad', 'crslist.txt'), active_only=False):
    cid = (r['prefix'] + r['level'] + r['century'] + r['decade'] + r['unit'] + (r['lab'] or '')).strip().upper()
    if cid not in want:
        continue
    inst = imap.get(r.get('inst') or r.get('institution') or '', '')
    keep = {k: v for k, v in r.items() if v not in (None, '')}
    print(cid, '|', inst, '|', json.dumps(keep, ensure_ascii=False))
