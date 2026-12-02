# -*- coding: utf-8 -*-
"""Batch 274: fetch catalogue pages and print a text window around a search term.

    python scratchpad/b274_fetch.py URL [TERM ...]      (run from Tools/)
"""
import html
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
url = sys.argv[1]
terms = sys.argv[2:]
r = requests.get(url, timeout=40, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130'})
t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', r.text, flags=re.S)
t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
t = re.sub(r'\s+', ' ', t)
print('HTTP', r.status_code, len(r.text), 'bytes', r.url)
if not terms:
    print(t[:3000])
for term in terms:
    for m in list(re.finditer(re.escape(term), t, flags=re.I))[:3]:
        print('--', term, '@', m.start())
        print(t[max(0, m.start() - 200): m.start() + 1500])
