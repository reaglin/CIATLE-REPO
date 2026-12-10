# -*- coding: utf-8 -*-
"""Batch 296: site base data and offerings.   python scratchpad/b296/site.py ID ..."""
import json
import sys
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')
B = 'https://floridacourserepo.com/api/v1/courses/'
for c in sys.argv[1:]:
    d = json.load(urllib.request.urlopen(B + c))['data']
    print({k: d.get(k) for k in ('courseId', 'title', 'stateTitle', 'creditHours', 'contactHours', 'hasGuide')})
    try:
        o = json.load(urllib.request.urlopen(B + c + '/offerings'))['data']
        o = o if isinstance(o, list) else o.get('offerings', o)
        print('   ', [(x.get('institution'), x.get('title'), x.get('credits'), x.get('clockHours')) for x in o])
    except Exception as e:  # noqa: BLE001
        print('    offerings:', e)
