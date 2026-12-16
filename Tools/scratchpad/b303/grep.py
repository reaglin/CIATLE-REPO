# -*- coding: utf-8 -*-
"""Batch 303: grep saved pages (html or pdf) for a pattern with context.  python scratchpad/b303/grep.py PATTERN [ctx] (from Tools/)"""
import glob
import html
import io
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
pat = re.compile(sys.argv[1], re.I)
ctx = int(sys.argv[2]) if len(sys.argv) > 2 else 400


def text(f):
    if f.endswith('.pdf'):
        from pypdf import PdfReader
        try:
            return '\n'.join((p.extract_text() or '') for p in PdfReader(f).pages)
        except Exception as e:  # noqa: BLE001
            return 'PDFERR %s' % e
    t = open(f, encoding='utf-8', errors='replace').read()
    t = re.sub(r'(?s)<(script|style).*?</\1>', ' ', t)
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t)))


for f in sorted(glob.glob('scratchpad/b303/pages/*')):
    t = text(f)
    for m in pat.finditer(t):
        print('==', f, m.start())
        print(t[max(0, m.start() - 80):m.start() + ctx])
