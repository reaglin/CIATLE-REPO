# -*- coding: utf-8 -*-
"""Batch 293: which Simple Syllabus sites answer, and their hits for a query.
    python scratchpad/b293/ssprobe.py "CTS 2123" site1 site2 ..."""
import io
import sys
import urllib.parse

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
q = sys.argv[1]
for site in sys.argv[2:]:
    u = 'https://%s.simplesyllabus.com/api2/doc-library-search?search=%s' % (site, urllib.parse.quote(q))
    try:
        r = requests.get(u, headers=H, timeout=30)
        items = r.json().get('items', []) if r.ok else []
        print(site, r.status_code, len(items), [(i['title'], i.get('term_name')) for i in items[:4]])
    except Exception as e:  # noqa: BLE001
        print(site, 'ERR', str(e)[:100])
