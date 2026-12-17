# -*- coding: utf-8 -*-
"""Batch 304: fetch URLs into scratchpad/b304/pages.  python scratchpad/b304/fetch.py URL ...  (from Tools/)"""
import hashlib
import os
import sys

import requests

H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
D = 'scratchpad/b304/pages'
os.makedirs(D, exist_ok=True)
for u in sys.argv[1:]:
    try:
        r = requests.get(u, headers=H, timeout=60, allow_redirects=True)
    except Exception as e:  # noqa: BLE001
        print('ERR', u, e)
        continue
    ext = '.pdf' if r.content[:4] == b'%PDF' else '.html'
    name = 'p_' + hashlib.md5(u.encode()).hexdigest()[:8] + ext
    open(os.path.join(D, name), 'wb').write(r.content)
    print(r.status_code, len(r.content), name, r.url)
