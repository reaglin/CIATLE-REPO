# -*- coding: utf-8 -*-
"""Batch 301: does each course have a live guide?   python scratchpad/b301/exists.py ID ..."""
import sys

import requests

for c in sys.argv[1:]:
    r = requests.get('https://floridacourserepo.com/api/v1/courses/%s/guide' % c, timeout=30)
    d = (r.json().get('data') or {}) if r.status_code == 200 else {}
    print('%-9s %s %s' % (c, r.status_code, (d.get('title') or '')[:70]))
