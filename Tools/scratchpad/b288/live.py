# -*- coding: utf-8 -*-
"""Batch 288: title and hasGuide on the live site for the given ids.  python scratchpad/b288/live.py ID ... (from Tools/)"""
import sys

import requests

for cid in sys.argv[1:]:
    r = requests.get('https://floridacourserepo.com/api/v1/courses/' + cid, timeout=30)
    d = (r.json().get('data') or {}) if r.ok else {}
    g = requests.get('https://floridacourserepo.com/api/v1/courses/' + cid + '/guide', timeout=30)
    print(cid, r.status_code, d.get('title'), '| listed' if d else '| not listed', '| guide', g.status_code)
