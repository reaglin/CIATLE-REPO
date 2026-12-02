# -*- coding: utf-8 -*-
"""Batch 270: every match of the ids in one PDF, pages first..last.

    python scratchpad/b270_pdfall.py <pdf> <first> <last> ID [ID ...]
"""
import io
import re
import sys

from pypdf import PdfReader

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
f, a, b, ids = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
pat = re.compile(r'\b(%s)\b' % '|'.join(r'%s ?%s' % (i[:3], i[3:]) for i in ids))
r = PdfReader(f)
if ids == ['PAGE']:
    for i in range(a - 1, b):
        print('== p.%d' % (i + 1), re.sub(r'\.{5,}', ' ', r.pages[i].extract_text() or '')[:3500])
    sys.exit(0)
for i in range(a - 1, min(b, len(r.pages))):
    t = r.pages[i].extract_text() or ''
    for m in pat.finditer(t):
        print('-- p.%d' % (i + 1), t[m.start():m.start() + 650].replace('\n', ' '))
