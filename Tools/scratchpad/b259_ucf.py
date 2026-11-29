"""Batch 259: UCF Kuali course detail for given ids (catalogue 2026-27 undergraduate)."""
import html
import io
import json
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CAT = '688b8960ddeb091644d2b1ca'
idx = json.load(io.open(os.path.join(HERE, 'ucf_courses.json'), encoding='utf-8'))
rows = idx if isinstance(idx, list) else idx.get('courses') or idx.get('data') or []
want = {a.upper() for a in sys.argv[1:]}
for r in rows:
    code = re.sub(r'\s+', '', str(r.get('__catalogCourseId') or r.get('code') or '')).upper()
    if code in want:
        url = 'https://ucf.kuali.co/api/v1/catalog/course/%s/%s' % (CAT, r['pid'])
        d = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}),
                                              timeout=30).read().decode('utf-8'))
        out = {}
        for k, v in d.items():
            if isinstance(v, str) and len(v) < 3000:
                out[k] = html.unescape(re.sub(r'<[^>]+>', ' ', v))
            elif isinstance(v, (dict, list)) and len(json.dumps(v)) < 1500:
                out[k] = v
        print('==', code, json.dumps(out, ensure_ascii=False)[:3500])
