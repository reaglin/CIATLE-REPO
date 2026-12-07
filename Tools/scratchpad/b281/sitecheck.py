# -*- coding: utf-8 -*-
"""Batch 281: which course pages exist on floridacourserepo.com (title, has a guide). Run from Tools/."""
import io
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
for c in sys.argv[1:]:
    r = requests.get('https://floridacourserepo.com/api/v1/courses/' + c, timeout=30)
    d = r.json() if r.headers.get('content-type', '').startswith('application/json') else {}
    x = d.get('data') or {}
    print(c, r.status_code, x.get('title'), 'guide' if x.get('hasGuide') else '', x.get('curriculumGuideUrl') or '')
