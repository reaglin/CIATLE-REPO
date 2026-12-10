# -*- coding: utf-8 -*-
"""Batch 300: confirm each guide is live and print the waiting request queue.   python scratchpad/b300/live.py"""
import requests

IDS = 'CTS2312 CTS2312C CTS2315 CTS2317C CTS2322C CTS2333 CTS2371C CTS2376C CTS2381 CTS2858'.split()
B = 'https://floridacourserepo.com/api/v1/'
for c in IDS:
    r = requests.get(B + 'courses/%s/guide' % c, timeout=30)
    d = (r.json().get('data') or {}) if r.status_code == 200 else {}
    print('%-9s %s cr=%s hrs=%s len=%s updated=%s' % (c, r.status_code, d.get('credits'), d.get('contactHours'),
                                                      len(d.get('htmlContent') or ''), d.get('updatedUtc')))
q = requests.get(B + 'queue/guides?status=waiting', timeout=30).json()['data']
items = q.get('items') if isinstance(q, dict) else q
print('waiting:', len(items), [(i['courseId'], i['status']) for i in items])
