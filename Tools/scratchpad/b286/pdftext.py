# -*- coding: utf-8 -*-
"""Batch 286: print the text of downloaded PDFs.  python scratchpad/b286/pdftext.py FILE [FROM_TEXT]  (from Tools/)"""
import io
import sys

from pypdf import PdfReader

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
t = '\n'.join(p.extract_text() for p in PdfReader(sys.argv[1]).pages)
if len(sys.argv) > 2:
    t = t[t.find(sys.argv[2]):]
print(t)
