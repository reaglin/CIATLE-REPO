# -*- coding: utf-8 -*-
"""Batch 305: fetch URLs into scratchpad/b305/pages and print a text window.
    python scratchpad/b305/fetch.py URL ...  (from Tools/)"""
import hashlib
import html
import os
import re
import sys

import requests

sys.stdout.reconfigure(encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
D = 'scratchpad/b305/pages'
os.makedirs(D, exist_ok=True)
KEY = r'kinesiology|exercise science'
args = sys.argv[1:]
if args and args[0].startswith('KEY='):
    KEY = args.pop(0)[4:]
for u in args:
    try:
        r = requests.get(u, headers=H, timeout=60, allow_redirects=True)
    except Exception as e:  # noqa: BLE001
        print('ERR', u, e)
        continue
    ext = '.pdf' if r.content[:4] == b'%PDF' else '.html'
    name = 'p_' + hashlib.md5(u.encode()).hexdigest()[:8] + ext
    open(os.path.join(D, name), 'wb').write(r.content)
    print('==', r.status_code, len(r.content), name, r.url)
    if ext == '.html':
        t = r.text
        t = re.sub(r'<script.*?</script>|<style.*?</style>', '', t, flags=re.S)
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
        ti = re.search(r'<title>(.*?)</title>', r.text, re.S)
        print('   title:', ti.group(1).strip()[:120] if ti else None)
        if KEY:
            for m in list(re.finditer(KEY, t, re.I))[:2]:
                print('   ...', t[max(0, m.start() - 150):m.start() + 450])
