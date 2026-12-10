# -*- coding: utf-8 -*-
"""Batch 292: fetch URLs with a browser UA; PDFs are text-extracted with pypdf. Saves text to
scratchpad/b292/pages/<md5>.txt and prints a window.   python scratchpad/b292/fetch.py [-n CHARS] URL ..."""
import hashlib
import html
import io
import os
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
out = 'scratchpad/b292/pages'
os.makedirs(out, exist_ok=True)
args = sys.argv[1:]
n = 1800
if args and args[0] == '-n':
    n = int(args[1])
    args = args[2:]
for u in args:
    try:
        r = requests.get(u, headers=H, timeout=45)
    except Exception as e:  # noqa: BLE001
        print('ERR', u, e)
        continue
    if r.content[:4] == b'%PDF':
        from pypdf import PdfReader
        t = '\n'.join((p.extract_text() or '') for p in PdfReader(io.BytesIO(r.content)).pages)
        t = re.sub(r'[ \t]+', ' ', t)
    else:
        t = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text)
        t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
        t = re.sub(r'\s+', ' ', t).strip()
    fn = os.path.join(out, hashlib.md5(u.encode()).hexdigest()[:10] + '.txt')
    open(fn, 'w', encoding='utf-8').write(u + '\n' + t)
    print('==', r.status_code, len(r.content), u, '->', fn)
    print(t[:n])
    print()
