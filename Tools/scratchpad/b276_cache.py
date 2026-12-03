# -*- coding: utf-8 -*-
"""Batch 276: print the Coursedog cache entries (FIU, FSCJ, NWFSC) for the given course codes.

    python scratchpad/b276_cache.py ETI1121 ESI3221 ...      (run from Tools/)
"""
import io
import json
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
want = set(sys.argv[1:])
KEYS = ('_id', 'code', 'name', 'longName', 'description', 'requisites', 'effectiveStartDate', 'effectiveEndDate',
        'status', 'notes')
for f in ('fiu', 'fscj', 'nwfsc'):
    d = json.load(io.open('scratchpad/%s_courses.json' % f, encoding='utf-8'))
    items = d if isinstance(d, list) else list(d.values())
    for it in items:
        if not isinstance(it, dict):
            continue
        code = (it.get('code') or '').replace(' ', '')
        if code in want:
            out = {k: it.get(k) for k in KEYS if it.get(k) not in (None, '', [], {})}
            cr = it.get('credits') or {}
            out['credits'] = (cr.get('creditHours'), cr.get('contactHours'))
            print('##', f, json.dumps(out, ensure_ascii=False)[:2500])
            print()
