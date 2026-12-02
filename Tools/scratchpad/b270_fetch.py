# -*- coding: utf-8 -*-
"""Batch 270: fetch pages and print status, <title> and text around keywords.

    python scratchpad/b270_fetch.py URL [URL ...] [--kw word,word]
"""
import html as H
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
args = sys.argv[1:]
kws = []
if '--kw' in args:
    i = args.index('--kw')
    kws = args[i + 1].split(',')
    args = args[:i] + args[i + 2:]
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
                    'Chrome/126.0 Safari/537.36', 'Accept-Language': 'en-US,en;q=0.9'}
for u in args:
    try:
        r = requests.get(u, headers=UA, timeout=40)
    except Exception as e:  # noqa: BLE001
        print('##', u, 'ERR', e)
        continue
    t = r.text
    title = re.search(r'<title[^>]*>(.*?)</title>', t, re.S | re.I)
    text = H.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', t))))
    print('##', r.status_code, r.url, '|', (H.unescape(title.group(1)).strip() if title else '')[:150])
    for k in kws:
        for m in list(re.finditer(re.escape(k), text, re.I))[:2]:
            print('   [%s]' % k, text[max(0, m.start() - 200):m.start() + 400])
