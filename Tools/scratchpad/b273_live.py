# -*- coding: utf-8 -*-
"""Batch 273: the live course record for each requested id, and the local draft of each twin.

    python scratchpad/b273_live.py      (run from Tools/)
"""
import io
import json
import os
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
IDS = ['ETI2411', 'ETD2320', 'ETS1531C', 'ETI2542C', 'ETS2550', 'ETS1680C', 'ETS1681C', 'ETS2681C', 'ETS2424C',
       'ETM1401C']
TWINS = ['ETI2411C', 'ETD2320C', 'ETS2550C', 'ETS2680C', 'ETM1401', 'ETS2681']
for c in IDS + TWINS:
    r = requests.get('https://floridacourserepo.com/api/v1/courses/' + c, timeout=30)
    d = (r.json().get('data') or {}) if r.status_code == 200 else {}
    g = requests.get('https://floridacourserepo.com/api/v1/courses/%s/guide' % c, timeout=30)
    print(c, r.status_code, '|', d.get('title'), '|', d.get('creditHours'), d.get('contactHours'), '| guide', g.status_code,
          '|', [(o.get('institution'), o.get('title'), o.get('credits')) for o in (d.get('offerings') or [])][:6])
    p = os.path.join('drafts', c + '_guide.json')
    if os.path.exists(p):
        j = json.load(io.open(p, encoding='utf-8'))
        print('   draft:', j['title'], j['credits'], j['contact_hours'], j.get('version'))
