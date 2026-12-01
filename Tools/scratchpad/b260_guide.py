"""Batch 260: print a live guide's text (tags stripped) — python scratchpad/b260_guide.py ID [chars]"""
import html
import re
import sys
import requests

r = requests.get('https://floridacourserepo.com/api/v1/courses/%s/guide' % sys.argv[1], timeout=30).json()['data']
t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', r.get('htmlContent') or r.get('html_content') or '')))
print(r.get('title'), '|', r.get('credits'), r.get('contactHours'), '|', r.get('prerequisites'))
print(t[:int(sys.argv[2]) if len(sys.argv) > 2 else 3000])
