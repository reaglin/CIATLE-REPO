# -*- coding: utf-8 -*-
"""Batch 312: SCNS flat-file rows and Coursedog cache records for given ids.  python scratchpad/b312_recs.py ID ..."""
import io, json, os, re, sys
sys.path.insert(0, 'scratchpad')
sys.stdout.reconfigure(encoding='utf-8')
import scns
import list_missing as lm
imap = json.load(io.open('scratchpad/inst_map.json', encoding='utf-8'))
W = set(sys.argv[1:])
for r in scns.parse_flatfile(lm.FLAT):
    if lm.cid_of(r).rstrip('CL') in W or lm.cid_of(r) in W:
        n = imap.get(r['institution'].lstrip('0'), r['institution'])
        print(lm.cid_of(r), r['status'], n[:30], '|', r.get('inst_title'), '|', r.get('state_title'), '|', r.get('credit'), r.get('clock_hours'), r.get('effective_date') or r.get('eff_date'))
for f in ('fiu', 'fau', 'fscj', 'nwfsc', 'fsu', 'ucf'):
    d = json.load(io.open('scratchpad/%s_courses.json' % f, encoding='utf-8'))
    rows = d if isinstance(d, list) else (d.get('data') or d.get('courses') or list(d.values()))
    if isinstance(rows, dict): rows = list(rows.values())
    for r in rows:
        if isinstance(r, dict) and str(r.get('code', '')).replace(' ', '') in W:
            print('--', f, r.get('code'), r.get('name') or r.get('longName'), r.get('status'), r.get('effectiveStartDate'), r.get('courseGroupId'))
            print('  ', re.sub('<[^>]+>', ' ', str(r.get('description')))[:1200])
            print('  ', str(r.get('requisites'))[:700], r.get('credits'))
