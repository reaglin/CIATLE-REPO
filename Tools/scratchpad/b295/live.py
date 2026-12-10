# -*- coding: utf-8 -*-
"""Batch 295: confirm each guide is live.   python scratchpad/b295/live.py ID ..."""
import json
import sys
import urllib.request

for c in sys.argv[1:]:
    try:
        d = json.load(urllib.request.urlopen('https://floridacourserepo.com/api/v1/courses/%s/guide' % c))['data']
        print('LIVE', c, '|', d.get('title'), '|', d.get('credits'), d.get('contactHours'), len(d.get('htmlContent') or ''))
    except Exception as e:  # noqa: BLE001
        print('MISSING', c, e)
