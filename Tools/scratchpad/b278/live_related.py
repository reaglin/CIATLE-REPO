# -*- coding: utf-8 -*-
"""Batch 278: live guides in the given prefixes whose titles match the batch's subjects.

    python scratchpad/b278/live_related.py ETI ETD CIS      (run from Tools/)
"""
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
PAT = r'CNC|NUMERIC|PRINT|BLUEPRINT|GRAPHIC|SECURITY|HACK|PENETRAT|LINEAR ALG|INDEPENDENT|DRAW|SKETCH|MACHIN|ETHIC'
for p in sys.argv[1:]:
    d = requests.get('https://floridacourserepo.com/api/v1/courses/catalog',
                     params={'prefix': p, 'hasGuide': 'true', 'pageSize': 1000}, timeout=60).json()['data']
    items = d.get('items') if isinstance(d, dict) else d
    if items is None and isinstance(d, dict):
        items = d.get('courses')
    for c in items or []:
        t = c.get('title') or ''
        if re.search(PAT, t.upper()):
            print(c.get('courseId') or c.get('id'), '|', t)
