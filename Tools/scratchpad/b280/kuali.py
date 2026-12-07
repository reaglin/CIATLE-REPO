# -*- coding: utf-8 -*-
"""Batch 280: UCF Kuali course details. python scratchpad/b280/kuali.py <catalogId>/<pid> ... (run from Tools/)"""
import io
import json
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
for p in sys.argv[1:]:
    d = requests.get('https://ucf.kuali.co/api/v1/catalog/course/' + p, timeout=30).json()
    keep = {k: v for k, v in d.items() if not k.startswith('_') or k == '__catalogCourseId'}
    s = re.sub(r'<[^>]+>', ' ', json.dumps(keep, ensure_ascii=False))
    print(s[:3000])
    print()
