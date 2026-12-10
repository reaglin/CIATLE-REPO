# -*- coding: utf-8 -*-
"""Batch 296: list the waiting guide requests in rank order.   python scratchpad/b296/waiting.py"""
import json
import urllib.request

d = json.load(urllib.request.urlopen('https://floridacourserepo.com/api/v1/queue/guides?status=waiting'))['data']
items = d if isinstance(d, list) else (d.get('items') or d.get('requests') or d)
for x in items:
    print(x.get('rank'), x.get('courseId'), '|', x.get('title'), '|', x.get('requestCount'), x.get('isListed'), x.get('hasGuide'))
