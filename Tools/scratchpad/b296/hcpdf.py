# -*- coding: utf-8 -*-
"""Batch 296: grep the Hillsborough 2026-27 catalogue PDF.   python scratchpad/b296/hcpdf.py REGEX"""
import re
import sys

from pypdf import PdfReader

sys.stdout.reconfigure(encoding='utf-8')
pat = re.compile(sys.argv[1])
r = PdfReader('scratchpad/b272/hc_2026_27.pdf')
for i, p in enumerate(r.pages):
    t = p.extract_text() or ''
    for m in pat.finditer(t):
        print('-- p', i + 1)
        print(t[max(0, m.start() - 50):m.end() + 900])
