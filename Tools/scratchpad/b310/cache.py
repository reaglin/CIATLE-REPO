# -*- coding: utf-8 -*-
"""Batch 310: print cached Coursedog records for the batch.  python scratchpad/b310/cache.py  (from Tools/)"""
import io
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
WANT = {'fiu': ['EEX4094', 'EEX3754', 'EEX4024', 'EEX3294', 'DEP2302'],
        'fau': ['EEX3754', 'EEX4094', 'EEX4024'],
        'fscj': ['DEP2302']}
for f, codes in WANT.items():
    d = json.load(io.open('scratchpad/%s_courses.json' % f, encoding='utf-8'))
    rows = d if isinstance(d, list) else (d.get('data') or d.get('courses') or list(d.values()))
    for r in rows:
        if r.get('code') in codes:
            print(f, r.get('code'), r.get('name') or r.get('longName'), '| status', r.get('status'),
                  '| eff', r.get('effectiveStartDate'), r.get('effectiveEndDate'))
            print('  desc:', (r.get('description') or '')[:900])
            for k in ('requisites', 'prerequisites', 'courseTypicallyOffered'):
                if r.get(k):
                    print('  ', k, str(r.get(k))[:400])
            cr = r.get('credits', {})
            print('  credits', cr.get('creditHours'), cr.get('contactHours'))
