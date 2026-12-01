"""Batch 262: print a draft guide as plain text.

    python scratchpad/b262_show.py ID [ID ...]
"""
import html
import io
import json
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
for cid in sys.argv[1:]:
    g = json.load(io.open('drafts/%s_guide.json' % cid, encoding='utf-8'))
    print('=====', cid, '|', g['title'], '|', g['credits'], g['contact_hours'])
    print('PREREQ:', g['prerequisites'])
    t = g['html_content']
    t = re.sub(r'<h2>', '\n\n## ', t)
    t = re.sub(r'<h3>', '\n### ', t)
    t = re.sub(r'<(li|p|tr|blockquote|div)[^>]*>', '\n', t)
    t = re.sub(r'<a href="([^"]+)">', r'[\1] ', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    print(html.unescape(re.sub(r'[ \t]+', ' ', t)))
