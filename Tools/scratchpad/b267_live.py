# -*- coding: utf-8 -*-
"""Batch 267: which ids have a live guide (title, credits, hours)."""
import io, sys, requests
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
for c in sys.argv[1:]:
    r = requests.get('https://floridacourserepo.com/api/v1/courses/%s/guide' % c, timeout=30)
    try:
        g = r.json().get('data') or {}
    except Exception:
        g = {}
    print(c, r.status_code, g.get('title'), g.get('credits'), g.get('contactHours'), g.get('version'))
