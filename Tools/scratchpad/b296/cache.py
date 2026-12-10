# -*- coding: utf-8 -*-
"""Batch 296: look up ids in the Coursedog caches (FSCJ, NWFSC, FIU, FAU).   python scratchpad/b296/cache.py ID ..."""
import glob
import html
import io
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
ids = {i.upper() for i in sys.argv[1:]}


def txt(v):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', str(v)))).strip()


for f in glob.glob('*_courses.json') + glob.glob('scratchpad/*_courses.json'):
    try:
        d = json.load(io.open(f, encoding='utf-8'))
    except Exception as e:  # noqa: BLE001
        print('skip', f, e)
        continue
    rows = d if isinstance(d, list) else (d.get('data') or d.get('courses') or list(d.values()))
    for r in rows:
        if not isinstance(r, dict):
            continue
        cid = (str(r.get('subjectCode', '')) + str(r.get('courseNumber', ''))).replace(' ', '').upper()
        if cid in ids:
            print('==', f, cid, '|', r.get('name') or r.get('longName'))
            for k in ('description', 'credits', 'requisites', 'learningOutcomes', 'topicalOutline', 'contactHours', 'effectiveStartDate',
                      'components', 'customFields'):
                if r.get(k):
                    print('  ', k, ':', txt(r[k])[:1500])
