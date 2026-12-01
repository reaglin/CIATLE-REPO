"""Batch 262: which twin courses already have live guides, and do local drafts exist.

    python scratchpad/b262_twins.py ID [ID ...]
"""
import json
import os
import sys
import urllib.request

for cid in sys.argv[1:]:
    local = os.path.exists('drafts/%s_guide.json' % cid)
    try:
        raw = urllib.request.urlopen('https://floridacourserepo.com/api/v1/courses/%s/guide' % cid, timeout=30).read()
        d = json.loads(raw)
        g = d.get('data') or {}
        print(cid, 'local' if local else '-', g.get('title'), g.get('credits'), g.get('contactHours'),
              len(g.get('htmlContent') or ''))
    except Exception as e:  # noqa: BLE001
        print(cid, 'local' if local else '-', 'NONE', e)
