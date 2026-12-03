# -*- coding: utf-8 -*-
"""Batch 278: is each course listed on the site (HTTP status of /api/v1/courses/{id})?  (run from Tools/)"""
import sys

import requests

for cid in sys.argv[1:]:
    r = requests.get('https://floridacourserepo.com/api/v1/courses/%s' % cid, timeout=30)
    print(cid, r.status_code)
