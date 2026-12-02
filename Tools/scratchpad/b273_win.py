# -*- coding: utf-8 -*-
"""Batch 273: fetch a page as text and print a window after each match of a literal string.

    python scratchpad/b273_win.py URL "ETS 2681" [chars] [max]      (run from Tools/)
"""
import html as H
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
u, key = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 800
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 3
r = requests.get(u, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0 Safari/537.36'},
                 timeout=60)
t = H.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text))))
print('##', r.status_code, r.url, len(t))
k = 0
for m in re.finditer(re.escape(key), t, re.I):
    print('  >', t[m.start():m.start() + n])
    k += 1
    if k >= mx:
        break
if not k:
    print('  (no match)', t[:300])
