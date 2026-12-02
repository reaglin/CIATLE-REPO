# -*- coding: utf-8 -*-
"""Batch 272: for each live guide id, print credits, contact hours, prerequisites, h2 headings and outside links."""
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
B = 'https://floridacourserepo.com/api/v1/courses/'
for c in sys.argv[1:]:
    d = requests.get(B + c + '/guide', timeout=30).json().get('data') or {}
    h = d.get('htmlContent') or d.get('html_content') or ''
    print('==', c, d.get('title'), '|', d.get('credits'), d.get('contactHours'), '| v', d.get('version'))
    print('   prereq:', (d.get('prerequisites') or '')[:300])
    print('   h2:', re.findall(r'<h2>(.*?)</h2>', h))
    for href in sorted(set(re.findall(r'href="(http[^"]+)"', h))):
        print('   ', href)
