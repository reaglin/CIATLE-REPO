# -*- coding: utf-8 -*-
"""Batch 272: download a PDF to scratchpad/b272/ (once) and print text around each search term.

    python scratchpad/b272_pdf.py URL NAME "ETI 1843|ETI 1701" [N]
"""
import io
import os
import re
import sys

import pypdf
import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
u, name, terms = sys.argv[1], sys.argv[2], sys.argv[3].split('|')
n = int(sys.argv[4]) if len(sys.argv) > 4 else 700
os.makedirs('scratchpad/b272', exist_ok=True)
p = os.path.join('scratchpad', 'b272', name)
if not os.path.exists(p):
    r = requests.get(u, timeout=120, headers={'User-Agent': 'Mozilla/5.0'})
    open(p, 'wb').write(r.content)
rd = pypdf.PdfReader(p)
for i, pg in enumerate(rd.pages):
    t = re.sub(r'\s+', ' ', pg.extract_text() or '')
    for term in terms:
        for m in re.finditer(re.escape(term), t):
            print('[p%d %s]' % (i + 1, term), t[m.start():m.start() + n])
            print()
