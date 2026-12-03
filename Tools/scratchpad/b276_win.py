# -*- coding: utf-8 -*-
"""Batch 276: fetch a page and print a window (BEFORE chars before, AFTER after) round each TERM.

    python scratchpad/b276_win.py URL BEFORE AFTER TERM [TERM ...]      (run from Tools/)
"""
import html
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
url, before, after, terms = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
r = requests.get(url, timeout=60, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130'})
t = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text)
t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
print('##', r.status_code, len(r.text), r.url)
for term in terms:
    i = t.find(term)
    print('--', term, '::', t[max(0, i - before): i + after] if i >= 0 else 'NOT FOUND')
