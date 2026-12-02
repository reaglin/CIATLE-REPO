# -*- coding: utf-8 -*-
"""Batch 270: is a guide live for each id?  python scratchpad/b270_live.py ID ..."""
import sys
import requests

for cid in sys.argv[1:]:
    r = requests.get('https://floridacourserepo.com/api/v1/courses/%s/guide' % cid, timeout=30)
    d = (r.json().get('data') or {}) if r.headers.get('content-type', '').startswith('application/json') else {}
    print(cid, r.status_code, (d.get('title') or '')[:80], len(d.get('htmlContent') or ''),
          d.get('credits'), d.get('contactHours'))
