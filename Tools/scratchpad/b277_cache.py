# -*- coding: utf-8 -*-
"""Batch 277: print Coursedog / Kuali cache entries (FAU, FSU, FIU, FSCJ, NWFSC, UCF) for the given course codes.

    python scratchpad/b277_cache.py MAS1305 MAS5331 ...      (run from Tools/)
"""
import io
import json
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
want = set(sys.argv[1:])
KEYS = ('_id', 'code', 'name', 'longName', 'title', 'description', 'requisites', 'effectiveStartDate',
        'effectiveEndDate', 'status', 'notes', 'customFields', 'pid')
for f in ('fau', 'fsu', 'fiu', 'fscj', 'nwfsc', 'ucf'):
    try:
        d = json.load(io.open('scratchpad/%s_courses.json' % f, encoding='utf-8'))
    except Exception as e:  # noqa: BLE001
        print('##', f, 'unreadable', e)
        continue
    items = d if isinstance(d, list) else list(d.values())
    for it in items:
        if not isinstance(it, dict):
            continue
        code = (it.get('code') or '').replace(' ', '')
        if not code:
            code = ((it.get('subjectCode') or '') + (it.get('number') or '')).replace(' ', '')
        if code in want:
            out = {k: it.get(k) for k in KEYS if it.get(k) not in (None, '', [], {})}
            cr = it.get('credits') or {}
            if isinstance(cr, dict):
                out['credits'] = (cr.get('creditHours'), cr.get('contactHours'))
            print('##', f, json.dumps(out, ensure_ascii=False)[:3000])
            print()
