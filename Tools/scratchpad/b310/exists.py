# -*- coding: utf-8 -*-
"""Batch 310: which course ids are listed on the site, and do they have a guide.  python scratchpad/b310/exists.py ID ..."""
import sys

import requests

for c in sys.argv[1:]:
    r = requests.get('https://floridacourserepo.com/api/v1/courses/' + c, timeout=30)
    if r.status_code != 200:
        print(c, 'HTTP', r.status_code)
        continue
    d = r.json().get('data') or {}
    g = requests.get('https://floridacourserepo.com/api/v1/courses/%s/guide' % c, timeout=30)
    print(c, '|', d.get('title'), '| guide', g.status_code)
