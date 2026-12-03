# -*- coding: utf-8 -*-
"""Batch 278: fetch each URL given on the command line as URL::KEY; print status, final URL, title and a window round KEY.

    python scratchpad/b278/fetch.py "https://example.edu/x::Credits" ...      (run from Tools/)
"""
import html
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130'}
ARGS = []
for arg in sys.argv[1:]:
    if arg.startswith('@'):
        ARGS += [ln.strip() for ln in io.open(arg[1:], encoding='utf-8') if ln.strip() and not ln.startswith('#')]
    else:
        ARGS.append(arg)
for arg in ARGS:
    url, _, key = arg.partition('::')
    try:
        r = requests.get(url, timeout=40, headers=UA)
        t = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text)
        title = re.search(r'(?is)<title[^>]*>(.*?)</title>', r.text)
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
        i = t.find(key) if key else 0
        print('##', r.status_code, len(r.content), url, '->', r.url if r.url != url else '=')
        print('   title:', html.unescape(title.group(1)).strip()[:120] if title else None)
        print('   ', key, '::', t[max(0, i - 100): i + 900] if i >= 0 else 'NOT FOUND')
    except Exception as e:  # noqa: BLE001
        print('##', 'ERR', url, e)
