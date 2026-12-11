# -*- coding: utf-8 -*-
"""Batch 301: fetch extra pages (name url) pairs given on the command line, save, print size.
    python scratchpad/b301/fetch2.py name url [name url ...]"""
import io
import sys
import time

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
a = sys.argv[1:]
for fn, u in zip(a[::2], a[1::2]):
    try:
        r = requests.get(u, headers=H, timeout=90)
        open('scratchpad/b301/pages/' + fn, 'wb').write(r.content)
        print(r.status_code, len(r.content), fn, r.url)
    except Exception as e:  # noqa: BLE001
        print('ERR', fn, e)
    time.sleep(1.5)
