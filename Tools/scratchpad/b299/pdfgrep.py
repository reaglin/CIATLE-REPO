# -*- coding: utf-8 -*-
"""Batch 299: print text around each match in a PDF.  python scratchpad/b299/pdfgrep.py <pdf> <regex> [chars]"""
import re
import sys

from pypdf import PdfReader

sys.stdout.reconfigure(encoding='utf-8')
pdf, pat = sys.argv[1], re.compile(sys.argv[2])
n = int(sys.argv[3]) if len(sys.argv) > 3 else 900
for i, p in enumerate(PdfReader(pdf).pages):
    t = p.extract_text() or ''
    for m in pat.finditer(t):
        print('=== p.%d ===' % (i + 1))
        print(t[max(0, m.start() - 100):m.start() + n])
