# -*- coding: utf-8 -*-
"""Batch 275: fetch several pages and print the first part of each page's text (or a window round TERM).

    python scratchpad/b275_fetch.py [--term TERM] URL [URL ...]      (run from Tools/)
"""
import html
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
args = sys.argv[1:]
term = None
if args and args[0] == '--term':
    term, args = args[1], args[2:]
for url in args:
    try:
        r = requests.get(url, timeout=40, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130'})
    except Exception as e:  # noqa: BLE001
        print('##', url, 'ERR', e)
        continue
    t = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text)
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
    print('##', r.status_code, len(r.text), r.url)
    if term:
        for m in list(re.finditer(re.escape(term), t, flags=re.I))[:2]:
            print('  ..', t[max(0, m.start() - 200): m.start() + 1500])
    else:
        print('  ', t[:2000])
