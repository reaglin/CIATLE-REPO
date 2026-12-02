# -*- coding: utf-8 -*-
"""Batch 269: show which related courses are listed on the site and whether they have a guide.

    python scratchpad/b269_live.py ETI1110C ETI2110 ...      (run from Tools/)
"""
import sys
import requests

BASE = 'https://floridacourserepo.com'
for cid in sys.argv[1:]:
    r = requests.get('%s/api/v1/courses/%s' % (BASE, cid), timeout=20)
    g = requests.get('%s/api/v1/courses/%s/guide' % (BASE, cid), timeout=20)
    if r.status_code != 200:
        print(cid, 'not listed', r.status_code)
        continue
    d = r.json().get('data') or {}
    title = ''
    if g.status_code == 200:
        title = ((g.json().get('data') or {}).get('title') or '')
    print(cid, '|', d.get('title'), '| offerings', len(d.get('offerings') or []), '| guide:', g.status_code, title[:60])
