# -*- coding: utf-8 -*-
"""Batch 298: is each course listed on the site, and does it have a guide?   python scratchpad/b298/exists.py ID ..."""
import sys

import requests

B = 'https://floridacourserepo.com/api/v1/courses/'
for c in sys.argv[1:]:
    r = requests.get(B + c, timeout=30)
    g = requests.get(B + c + '/guide', timeout=30)
    t = (r.json().get('data') or {}).get('title') if r.ok else None
    gt = ((g.json().get('data') or {}).get('title') if g.ok else None)
    print('%-9s listed=%s %-45s guide=%s' % (c, r.status_code, (t or '')[:45], gt))
