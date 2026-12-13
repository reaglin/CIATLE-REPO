# -*- coding: utf-8 -*-
"""Batch 302: print raw-HTML context of a regex in a draft.  python scratchpad/b302/ctx.py ID regex [width]"""
import io
import json
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
d = json.load(open('drafts/%s_guide.json' % sys.argv[1], encoding='utf-8'))
w = int(sys.argv[3]) if len(sys.argv) > 3 else 250
print({k: v for k, v in d.items() if k != 'html_content'})
h = d['html_content']
for i, m in enumerate(re.finditer(sys.argv[2], h)):
    print('[%d]' % i, h[max(0, m.start() - w):m.end() + w].replace('\n', ' '))
    print()
