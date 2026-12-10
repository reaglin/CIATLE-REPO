# -*- coding: utf-8 -*-
"""Batch 295: show each course's base data on the site.   python scratchpad/b295/base.py ID ..."""
import json
import sys
import urllib.request

for c in sys.argv[1:]:
    d = json.load(urllib.request.urlopen('https://floridacourserepo.com/api/v1/courses/%s' % c))['data']
    print({k: d.get(k) for k in ('courseId', 'title', 'stateTitle', 'creditHours', 'contactHours', 'hasGuide')})
