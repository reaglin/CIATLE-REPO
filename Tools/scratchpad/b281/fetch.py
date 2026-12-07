# -*- coding: utf-8 -*-
"""Batch 281: fetch catalogue pages and print their text near a search term.

    python scratchpad/b281/fetch.py <url> [term ...]      (run from Tools/)

Prints status, final URL, byte count, and 1,200 characters of text around each term (or the start of the text).
"""
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
                    'Chrome/124.0 Safari/537.36'}
url, terms = sys.argv[1], sys.argv[2:]
r = requests.get(url, headers=UA, timeout=40)
print('HTTP', r.status_code, r.url, len(r.content), 'bytes', r.headers.get('content-type'))
if 'pdf' in (r.headers.get('content-type') or ''):
    import pypdf
    text = '\n'.join(p.extract_text() or '' for p in pypdf.PdfReader(io.BytesIO(r.content)).pages)
else:
    text = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', r.text, flags=re.S)
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'&nbsp;|&#160;', ' ', text)
    text = re.sub(r'\s+', ' ', text)
if not terms:
    print(text[:2500])
for t in terms:
    hits = [m.start() for m in re.finditer(re.escape(t), text)]
    print('== %s: %d hit(s)' % (t, len(hits)))
    for h in hits[:2]:
        print(text[max(0, h - 100):h + 1200])
        print('--')
