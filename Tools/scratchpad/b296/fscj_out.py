# -*- coding: utf-8 -*-
"""Batch 296: FSCJ cache outcomes (customFields 4NUhC) for an id.   python scratchpad/b296/fscj_out.py CTS2371"""
import io
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
d = json.load(io.open('scratchpad/fscj_courses.json', encoding='utf-8'))
rows = d if isinstance(d, list) else (d.get('data') or d.get('courses') or list(d.values()))
for r in rows:
    if not isinstance(r, dict):
        continue
    cid = (str(r.get('subjectCode', '')) + str(r.get('courseNumber', ''))).replace(' ', '').upper()
    if cid in sys.argv[1:]:
        cf = r.get('customFields') or {}
        print('==', cid, r.get('effectiveStartDate'), r.get('effectiveEndDate'), r.get('status'), cf.get('preRequisites'))
        for o in cf.get('4NUhC') or []:
            print('  -', o.get('iIl3l'))
        for k, v in cf.items():
            if isinstance(v, list) and v and isinstance(v[0], dict) and k != '4NUhC':
                for o in v:
                    print('  ', k, {kk: vv for kk, vv in o.items() if isinstance(vv, (str, int))})
