# -*- coding: utf-8 -*-
"""Batch 286: fetch catalogue pages with a browser user agent and save them.
    python scratchpad/b286/probe.py NAME URL [NAME URL ...]   (from Tools/; saves to scratchpad/b286/dl/NAME)"""
import os
import sys

import requests

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36'
os.makedirs('scratchpad/b286/dl', exist_ok=True)
a = sys.argv[1:]
for name, url in zip(a[::2], a[1::2]):
    try:
        r = requests.get(url, headers={'User-Agent': UA}, timeout=40)
        open(os.path.join('scratchpad/b286/dl', name), 'wb').write(r.content)
        print(name, r.status_code, len(r.content), r.headers.get('content-type'))
    except Exception as e:
        print(name, 'ERR', e)
