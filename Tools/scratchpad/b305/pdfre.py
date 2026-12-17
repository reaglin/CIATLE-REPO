# -*- coding: utf-8 -*-
"""python scratchpad/b305/pdfre.py <pdf> <regex> [width]"""
import io, re, sys
from pypdf import PdfReader
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
f, pat = sys.argv[1], sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 300
for i, p in enumerate(PdfReader(f).pages):
    t = re.sub(r'\s+', ' ', p.extract_text() or '')
    for m in list(re.finditer(pat, t, re.I))[:2]:
        print('-- p.%d' % (i + 1), t[max(0, m.start() - w):m.start() + w])
