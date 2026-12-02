# -*- coding: utf-8 -*-
"""Batch 270: is each course listed on the site (any course page a guide links to)?"""
import sys
import requests

for cid in sys.argv[1:]:
    r = requests.get('https://floridacourserepo.com/api/v1/courses/%s' % cid, timeout=30)
    d = (r.json().get('data') or {}) if r.status_code == 200 else {}
    print(cid, r.status_code, d.get('title'), d.get('offeringCount'))
