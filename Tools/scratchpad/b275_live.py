# -*- coding: utf-8 -*-
"""Batch 275: the live course record and guide state for each requested id and its twins.

    python scratchpad/b275_live.py [IDS...]      (run from Tools/)
"""
import io
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
IDS = sys.argv[1:] or ['ETI1720C', 'ETI1700', 'ETI2420', 'EIN4451', 'ETI1100', 'ETI1117', 'ETI2110C', 'ETI2111C',
                       'ETI3173C', 'ETI1180C']
for c in IDS:
    r = requests.get('https://floridacourserepo.com/api/v1/courses/' + c, timeout=30)
    d = (r.json().get('data') or {}) if r.status_code == 200 else {}
    g = requests.get('https://floridacourserepo.com/api/v1/courses/%s/guide' % c, timeout=30)
    gt = ''
    if g.status_code == 200:
        gd = g.json().get('data') or {}
        gt = '%s %s/%s' % (gd.get('title'), gd.get('credits'), gd.get('contactHours'))
    print(c, r.status_code, '|', d.get('title'), '|', d.get('creditHours'), d.get('contactHours'), '| guide',
          g.status_code, gt, '|', [(o.get('institution'), o.get('credits')) for o in (d.get('offerings') or [])][:8])
