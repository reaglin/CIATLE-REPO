# -*- coding: utf-8 -*-
"""Batch 277: is there a live guide for each id?  python scratchpad/b277_live.py ID [ID ...]   (run from Tools/)"""
import io
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
for cid in sys.argv[1:]:
    try:
        r = requests.get('https://floridacourserepo.com/api/v1/courses/%s/guide' % cid, timeout=30)
        d = r.json() if r.headers.get('content-type', '').startswith('application/json') else {}
        g = d.get('data') or {}
        print(cid, r.status_code, d.get('success'), (g.get('title') or '')[:60], g.get('credits'), g.get('contactHours'),
              g.get('version'), len(g.get('htmlContent') or ''))
    except Exception as e:  # noqa: BLE001
        print(cid, 'ERR', e)
