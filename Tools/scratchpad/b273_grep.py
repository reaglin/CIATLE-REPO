# -*- coding: utf-8 -*-
"""Batch 273: fetch a page (browser UA) and print every match of a regex with context.

    python scratchpad/b273_grep.py URL "regex" [N]      (run from Tools/)
"""
import html as H
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
u, pat = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 200
r = requests.get(u, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0 Safari/537.36'},
                 timeout=60)
t = H.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text))))
print('##', r.status_code, r.url, len(t))
for m in re.finditer(pat, t, re.I):
    print('  >', t[max(0, m.start() - 40):m.start() + n])
