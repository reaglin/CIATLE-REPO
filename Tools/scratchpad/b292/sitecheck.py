# -*- coding: utf-8 -*-
"""Batch 291: what the live site holds for the given ids.  python scratchpad/b291/sitecheck.py ID ..."""
import sys

import requests

B = 'https://floridacourserepo.com/api/v1/courses/'
for c in sys.argv[1:]:
    r = requests.get(B + c + '/offerings', timeout=30)
    if r.status_code != 200:
        print(c, 'HTTP', r.status_code)
        continue
    d = r.json()['data']
    co = d['course']
    offs = ', '.join(f"{o['institution']} {o['credits']}" for o in d['offerings'])
    print(c, '|', co['title'], '|', co['creditHours'], 'cr | guide', co['hasGuide'], '|', offs)
