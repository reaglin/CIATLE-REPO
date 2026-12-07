# -*- coding: utf-8 -*-
"""Batch 281: list UCF's 2026-2027 Kuali catalogue courses whose code matches the arguments.

    python scratchpad/b281/kuali_find.py MAS4904 MAS6909      (run from Tools/)

Prints catalogue, code, title and the <catalogId>/<pid> that scratchpad/b280/kuali.py takes.
"""
import io
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
CATS = {'UG 2026-27': '688b8960ddeb091644d2b1ca', 'GR 2026-27': '69f8a823d7e6fbc6da4e875b'}
want = set(sys.argv[1:])
for label, cat in CATS.items():
    r = requests.get('https://ucf.kuali.co/api/v1/catalog/courses/' + cat, timeout=60)
    data = r.json()
    print(label, 'HTTP', r.status_code, len(data), 'courses')
    for h in data:
        code = (h.get('__catalogCourseId') or '').replace(' ', '')
        if code in want or any(code.startswith(w) for w in want if len(w) < 7):
            print('  ', code, '|', h.get('title'), '|', cat + '/' + str(h.get('pid')))
