# -*- coding: utf-8 -*-
"""Batch 286: confirm each guide is live and count the waiting requests.  python scratchpad/b286/live.py (from Tools/)"""
import requests

BASE = 'https://floridacourserepo.com/api/v1'
for cid in ['CAI5026', 'CAI5335', 'CAI4105', 'CAI4104', 'CAI3821C', 'CAI3822C', 'CAI2820C', 'CAI2820', 'CAI2800', 'CAI1020']:
    r = requests.get(BASE + '/courses/' + cid + '/guide', timeout=30)
    d = (r.json() or {}).get('data') or {}
    print(cid, r.status_code, d.get('title'), d.get('credits'), d.get('contactHours'), len(d.get('htmlContent') or ''))
w = requests.get(BASE + '/queue/guides?status=waiting', timeout=30).json()['data']
items = w['items'] if isinstance(w, dict) and 'items' in w else w
print('waiting:', len(items), [i['courseId'] for i in items])
