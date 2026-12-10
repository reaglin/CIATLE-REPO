# -*- coding: utf-8 -*-
"""Batch 299: check every /courses/ link in the batch's drafts is listed on the site.   python scratchpad/b299/links_in.py"""
import json
import re

import requests

IDS = 'CET2894C CET4885 CET6882 CTS1106C CTS1132C CTS1321 CTS1387 CTS1387C CTS2106C CTS2301C'.split()
B = 'https://floridacourserepo.com/api/v1/courses/'
linked = set()
for c in IDS:
    h = json.load(open('drafts/%s_guide.json' % c, encoding='utf-8'))['html_content']
    linked |= set(re.findall(r'href="/courses/([A-Z0-9-]+)"', h))
for c in sorted(linked):
    r = requests.get(B + c, timeout=30)
    g = requests.get(B + c + '/guide', timeout=30)
    print('%-9s listed=%s guide=%s%s' % (c, r.status_code, g.status_code, '' if c not in IDS else '  (this batch)'))
