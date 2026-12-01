"""Batch 260: every /courses/{id} link in the drafts must resolve on the site (run from Tools/)."""
import io
import json
import re
import sys

import requests

ids = set()
for cid in sys.argv[1:]:
    g = json.load(io.open('drafts/%s_guide.json' % cid, encoding='utf-8'))
    ids |= set(re.findall(r'href="/courses/([A-Z0-9-]+)"', g['html_content']))
for i in sorted(ids):
    r = requests.get('https://floridacourserepo.com/api/v1/courses/%s' % i, timeout=30)
    print(i, r.status_code)
