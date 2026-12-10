# -*- coding: utf-8 -*-
"""Batch 296: does the site list each id (for /courses/{id} links)?   python scratchpad/b296/exists.py ID ..."""
import json
import sys
import urllib.error
import urllib.request

for c in sys.argv[1:]:
    try:
        d = json.load(urllib.request.urlopen('https://floridacourserepo.com/api/v1/courses/%s' % c))['data']
        print('OK ', c, '|', d.get('title'), '| guide' if d.get('hasGuide') else '')
    except urllib.error.HTTPError as e:
        print('NO ', c, e.code)
