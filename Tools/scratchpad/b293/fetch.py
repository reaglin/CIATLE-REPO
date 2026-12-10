# -*- coding: utf-8 -*-
"""Batch 293: fetch URLs with a browser UA, save text to scratchpad/b293/pages/, print a window of text.
    python scratchpad/b293/fetch.py URL [URL ...]   (optional: --grep REGEX to print matches only)"""
import hashlib
import html
import io
import os
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
out = 'scratchpad/b293/pages'
os.makedirs(out, exist_ok=True)
args = sys.argv[1:]
pat = None
if args and args[0] == '--grep':
    pat = re.compile(args[1], re.I)
    args = args[2:]
for u in args:
    try:
        r = requests.get(u, headers=H, timeout=45)
    except Exception as e:  # noqa: BLE001
        print('ERR', u, e)
        continue
    if r.headers.get('content-type', '').startswith('application/pdf'):
        fn = os.path.join(out, hashlib.md5(u.encode()).hexdigest()[:10] + '.pdf')
        open(fn, 'wb').write(r.content)
        try:
            import pypdf
            t = ' '.join((p.extract_text() or '') for p in pypdf.PdfReader(fn).pages)
        except Exception as e:  # noqa: BLE001
            t = 'PDF-ERR %s' % e
    else:
        t = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r.text)
        t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    t = re.sub(r'\s+', ' ', t).strip()
    fn = os.path.join(out, hashlib.md5(u.encode()).hexdigest()[:10] + '.txt')
    open(fn, 'w', encoding='utf-8').write(u + '\n' + t)
    print('==', r.status_code, len(r.content), u, '->', fn)
    if pat:
        for m in pat.finditer(t):
            print('  ...', t[max(0, m.start() - 300):m.end() + 1200])
            print()
    else:
        print(t[:1800])
    print()
