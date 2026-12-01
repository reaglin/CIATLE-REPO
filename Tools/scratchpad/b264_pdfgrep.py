# -*- coding: utf-8 -*-
"""Batch 264: grep downloaded catalogue PDFs for course ids.

    python scratchpad/b264_pdfgrep.py <dir> ID [ID ...]
"""
import glob
import io
import os
import re
import sys

from pypdf import PdfReader

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
d, ids = sys.argv[1], sys.argv[2:]
pat = re.compile(r'\b(%s)\b' % '|'.join(r'%s ?%s' % (i[:3], i[3:]) for i in ids))
for f in sorted(glob.glob(os.path.join(d, '*.pdf'))):
    try:
        r = PdfReader(f)
        first = (r.pages[0].extract_text() or '')[:120].replace('\n', ' ')
    except Exception as e:  # noqa: BLE001
        print('##', os.path.basename(f), 'ERR', e)
        continue
    print('##', os.path.basename(f), len(r.pages), 'pages |', first)
    shown = 0
    for i, p in enumerate(r.pages):
        t = p.extract_text() or ''
        for m in pat.finditer(t):
            print('  -- p.%d' % (i + 1), t[max(0, m.start() - 80):m.start() + 700].replace('\n', ' '))
            shown += 1
            break
        if shown >= 6:
            break
