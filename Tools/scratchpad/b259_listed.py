"""Batch 259: is each course listed on the site (course page exists)?"""
import json
import sys
import urllib.request

for cid in sys.argv[1:]:
    try:
        r = urllib.request.urlopen(urllib.request.Request(
            'https://floridacourserepo.com/api/v1/courses/%s' % cid, headers={'User-Agent': 'fcr-tools'}), timeout=20)
        d = (json.loads(r.read().decode('utf-8')).get('data') or {})
        print(cid, 'LISTED', d.get('title'), d.get('creditHours'), d.get('contactHours'),
              len(d.get('offerings') or []))
    except Exception as e:  # noqa: BLE001
        print(cid, 'not listed', e)
