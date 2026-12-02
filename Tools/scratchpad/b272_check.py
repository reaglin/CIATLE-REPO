# -*- coding: utf-8 -*-
"""Batch 272: fetch each URL and print status, final URL, title and the first 260 characters of text after an optional
marker (URL|marker). Used to check every outside link before it goes into a guide."""
import html as H
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
                    'Chrome/126.0 Safari/537.36', 'Accept-Language': 'en-US,en;q=0.9'}
for arg in sys.argv[1:]:
    u, _, mark = arg.partition('|')
    try:
        r = requests.get(u, headers=UA, timeout=40)
    except Exception as e:  # noqa: BLE001
        print('## ERR', u, e)
        continue
    t = H.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text))))
    title = re.search(r'<title[^>]*>(.*?)</title>', r.text, re.S | re.I)
    print('##', r.status_code, r.url, '|', (H.unescape(title.group(1)).strip() if title else '')[:100])
    if mark:
        i = t.lower().find(mark.lower())
        print('    ', t[i:i + 260] if i >= 0 else '(marker not found)')
