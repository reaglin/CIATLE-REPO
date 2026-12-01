# -*- coding: utf-8 -*-
"""Batch 266: which related guides are already live.

    python scratchpad/b266_related.py ID ...     (run from Tools/)
"""
import json
import sys
import urllib.error
import urllib.request

BASE = 'https://floridacourserepo.com/api/v1'
for cid in sys.argv[1:]:
    try:
        with urllib.request.urlopen('%s/courses/%s/guide' % (BASE, cid), timeout=30) as r:
            d = json.load(r)['data']
        print(cid, 'LIVE |', d.get('title'), '|', d.get('credits'), '|', d.get('contactHours'))
    except urllib.error.HTTPError as e:
        print(cid, 'none', e.code)
