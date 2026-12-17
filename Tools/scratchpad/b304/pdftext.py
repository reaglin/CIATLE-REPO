# -*- coding: utf-8 -*-
"""Batch 304: dump a PDF's text to <file>.txt.  python -I scratchpad/b304/pdftext.py <pdf> ...  (from Tools/)"""
import io
import re
import sys

from pypdf import PdfReader

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
for path in sys.argv[1:]:
    t = '\n'.join((p.extract_text() or '') for p in PdfReader(path).pages)
    t = re.sub(r'[ \t]+', ' ', t)
    io.open(path + '.txt', 'w', encoding='utf-8').write(t)
    print(path, len(t))
