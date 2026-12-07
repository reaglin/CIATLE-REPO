# -*- coding: utf-8 -*-
"""Batch 281: find UCF 2026-2027 graduate programmes whose text mentions a term, and print the text around it.

    python scratchpad/b281/kuali_prog.py "MAS 6909" "Mathematical Science"      (run from Tools/)
"""
import io
import json
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
CAT = '69f8a823d7e6fbc6da4e875b'
progs = requests.get('https://ucf.kuali.co/api/v1/catalog/programs/' + CAT, timeout=60).json()
print(len(progs), 'programmes')
name_filter = sys.argv[2] if len(sys.argv) > 2 else ''
for p in progs:
    title = p.get('title') or ''
    if name_filter and name_filter.lower() not in title.lower():
        continue
    d = requests.get('https://ucf.kuali.co/api/v1/catalog/program/%s/%s' % (CAT, p.get('pid')), timeout=60).json()
    text = re.sub(r'<[^>]+>', ' ', json.dumps(d, ensure_ascii=False))
    text = re.sub(r'\\n|\s+', ' ', text)
    for m in re.finditer(re.escape(sys.argv[1]), text):
        print('##', title, '|', p.get('pid'))
        print(text[max(0, m.start() - 700):m.start() + 500])
        print()
