# -*- coding: utf-8 -*-
"""Batch 264: print the text after each occurrence of a course id in a page range of a PDF.

    python scratchpad/b264_pdfdesc.py <pdf> <first_page> <last_page> "CGS 1540" ["CTS 2445" ...]
"""
import io
import sys

from pypdf import PdfReader

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
pdf, lo, hi, keys = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
r = PdfReader(pdf)
print('PAGES', len(r.pages), '| p2:', ' '.join((r.pages[1].extract_text() or '')[:200].split()))
for i in range(max(0, lo - 1), min(hi, len(r.pages))):
    t = r.pages[i].extract_text() or ''
    for k in keys:
        j = t.find(k)
        while j >= 0:
            print('p.%d %s | %s' % (i + 1, k, ' '.join(t[j:j + 800].split())))
            j = t.find(k, j + 1)
