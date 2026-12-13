# -*- coding: utf-8 -*-
"""Batch 302: fetch a PDF into scratchpad/b302/pages/ and print text around a regex.
    python scratchpad/b302/pdfgrep.py name.pdf url regex  (from Tools/)"""
import io
import re
import sys

import requests
from pypdf import PdfReader

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
name, url, rx = sys.argv[1], sys.argv[2], sys.argv[3]
r = requests.get(url, headers=H, timeout=120)
print(r.status_code, len(r.content), r.headers.get('content-type'))
path = 'scratchpad/b302/pages/' + name
open(path, 'wb').write(r.content)
t = '\n'.join((p.extract_text() or '') for p in PdfReader(path).pages)
t = re.sub(r'[ \t]+', ' ', t)
for m in list(re.finditer(rx, t))[:6]:
    print('----', t[max(0, m.start() - 300):m.start() + 500])
