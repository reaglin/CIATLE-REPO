# -*- coding: utf-8 -*-
"""Batch 305: is each course listed on floridacourserepo.com?  python scratchpad/b305/listed.py ID ..."""
import sys

import requests

for c in sys.argv[1:]:
    try:
        j = requests.get('https://floridacourserepo.com/api/v1/courses/' + c, timeout=30).json()
        d = j.get('data') or {}
        print(c, j.get('success'), (d.get('title') or '')[:60], 'guide' if d.get('hasGuide') or d.get('guide') else '')
    except Exception as e:  # noqa: BLE001
        print(c, 'ERR', e)
