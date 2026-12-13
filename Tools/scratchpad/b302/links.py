# -*- coding: utf-8 -*-
"""Batch 302: list links on a page whose href or text matches a regex.  python scratchpad/b302/links.py url regex"""
import html
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
r = requests.get(sys.argv[1], headers=H, timeout=90)
print(r.status_code, len(r.content))
for m in re.finditer(r'(?is)<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', r.text):
    href, txt = m.group(1), re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', m.group(2)))).strip()
    if re.search(sys.argv[2], href + ' ' + txt, re.I):
        print(txt[:80], '|', href)
# also show text around the regex
t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text))))
for m in list(re.finditer(sys.argv[2], t, re.I))[:3]:
    print('  ..', t[max(0, m.start() - 150):m.start() + 300])
