# -*- coding: utf-8 -*-
"""Batch 274: the live course record and guide state for each requested id and its twins.

    python scratchpad/b274_live.py      (run from Tools/)
"""
import io
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
IDS = ['EET2515C', 'EET2527C', 'ETI2843C', 'ETI1486C', 'EET2271C']
TWINS = ['EET2515', 'EET2527', 'ETI2843', 'ETI1486', 'EET2271', 'ETI1843', 'ETI1843C', 'ETS1511', 'ETS1511C',
         'EET1025C', 'EET1084C', 'ETI1701', 'CAI2100C', 'COP2034C', 'EEL4205', 'ETS2527', 'EET2524']
for c in IDS + TWINS:
    r = requests.get('https://floridacourserepo.com/api/v1/courses/' + c, timeout=30)
    d = (r.json().get('data') or {}) if r.status_code == 200 else {}
    g = requests.get('https://floridacourserepo.com/api/v1/courses/%s/guide' % c, timeout=30)
    gt = ''
    if g.status_code == 200:
        gd = g.json().get('data') or {}
        gt = '%s %s/%s' % (gd.get('title'), gd.get('credits'), gd.get('contactHours'))
    print(c, r.status_code, '|', d.get('title'), '|', d.get('creditHours'), d.get('contactHours'), '| guide',
          g.status_code, gt, '|', [(o.get('institution'), o.get('credits')) for o in (d.get('offerings') or [])][:8])
