# -*- coding: utf-8 -*-
"""Batch 270: print a live guide's text (tags stripped) for reading.  python scratchpad/b270_dump.py ID"""
import html as H
import io
import re
import sys
import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
for cid in sys.argv[1:]:
    d = requests.get('https://floridacourserepo.com/api/v1/courses/%s/guide' % cid, timeout=30).json()['data']
    t = d.get('htmlContent') or ''
    t = re.sub(r'</(p|li|h2|h3|tr|blockquote|div)>', '\n', t)
    t = re.sub(r'<(h2|h3)>', '\n## ', t)
    t = H.unescape(re.sub(r'<[^>]+>', ' ', t))
    print('=' * 20, cid, d.get('title'), d.get('credits'), d.get('contactHours'), '| prereq:', d.get('prerequisites'))
    print(re.sub(r'[ \t]+', ' ', t))
