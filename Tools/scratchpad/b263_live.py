"""Batch 263: which of these courses already have a live guide?

    python scratchpad/b263_live.py ID [ID ...]
"""
import sys
import requests

for cid in sys.argv[1:]:
    r = requests.get('https://floridacourserepo.com/api/v1/courses/%s/guide' % cid, timeout=30)
    body = r.text[:110].replace('\n', ' ')
    print('%-9s %s %s' % (cid, r.status_code, body))
