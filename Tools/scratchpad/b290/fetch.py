# -*- coding: utf-8 -*-
"""Batch 290: fetch URLs with a browser UA, save text to scratchpad/b290/pages/, print a window of text.
    run.py scratchpad/b290/fetch.py URL [URL ...]"""
import hashlib
import html
import io
import os
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
out = 'scratchpad/b290/pages'
os.makedirs(out, exist_ok=True)
for u in sys.argv[1:]:
    try:
        r = requests.get(u, headers=H, timeout=45)
    except Exception as e:  # noqa: BLE001
        print('ERR', u, e)
        continue
    t = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    t = re.sub(r'\s+', ' ', t).strip()
    fn = os.path.join(out, hashlib.md5(u.encode()).hexdigest()[:10] + '.txt')
    open(fn, 'w', encoding='utf-8').write(u + '\n' + t)
    print('==', r.status_code, len(r.content), u, '->', fn)
    print(t[:1800])
    print()
