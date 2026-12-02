# -*- coding: utf-8 -*-
"""Batch 271: fetch a page and print N characters of text after each keyword (all matches, up to 4).

    python scratchpad/b271_fetch.py URL "kw1|kw2" [N]
"""
import html as H
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
u, kws = sys.argv[1], sys.argv[2].split('|')
n = int(sys.argv[3]) if len(sys.argv) > 3 else 900
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
                    'Chrome/126.0 Safari/537.36', 'Accept-Language': 'en-US,en;q=0.9'}
r = requests.get(u, headers=UA, timeout=40)
t = r.text
text = H.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', t))))
title = re.search(r'<title[^>]*>(.*?)</title>', t, re.S | re.I)
print('##', r.status_code, r.url, len(t), '|', (H.unescape(title.group(1)).strip() if title else '')[:150])
for k in kws:
    for m in list(re.finditer(re.escape(k), text, re.I))[:4]:
        print('   [%s]' % k, text[m.start():m.start() + n])
        print()
