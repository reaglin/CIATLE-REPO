# -*- coding: utf-8 -*-
"""Batch 265: confirm the guides are live and list what is still waiting.

    python scratchpad/b265_confirm.py MAT0018 MAT0028 MAT0022     (run from Tools/)
"""
import json
import sys
import urllib.request

BASE = 'https://floridacourserepo.com/api/v1'


def get(path):
    with urllib.request.urlopen(BASE + path, timeout=30) as r:
        return json.load(r)['data']


for cid in sys.argv[1:]:
    d = get('/courses/%s/guide' % cid)
    print(cid, '|', d.get('title'), '|', d.get('credits'), '|', d.get('contactHours'), '|',
          len(d.get('htmlContent') or ''), '|', (d.get('prerequisites') or '')[-40:])
q = get('/queue/guides?status=waiting')
print('waiting:', q.get('waiting'), [i['courseId'] for i in q.get('items', [])])
