# -*- coding: utf-8 -*-
"""Batch 300: is each related course listed on the site, and does it have a guide?   python scratchpad/b300/site.py ID ..."""
import sys

import requests

B = 'https://floridacourserepo.com/api/v1/courses/'
for c in sys.argv[1:]:
    r = requests.get(B + c, timeout=30)
    g = requests.get(B + c + '/guide', timeout=30)
    t = ''
    if r.status_code == 200:
        d = r.json().get('data') or {}
        t = '%s | state=%s | cr=%s hrs=%s' % (d.get('title'), d.get('stateTitle'), d.get('creditHours'), d.get('contactHours'))
    print('%-9s listed=%s guide=%s %s' % (c, r.status_code, g.status_code, t))
