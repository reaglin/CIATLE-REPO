# -*- coding: utf-8 -*-
"""Batch 297: programme info, structure and industry certifications from a saved CPALMS programme.
    python scratchpad/b297/cpinfo.py 0511100302   (from Tools/)"""
import io
import json
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
d = json.load(open('scratchpad/b292/cp_%s.json' % sys.argv[1], encoding='utf-8'))


def txt(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', str(h or ''))).strip()


pi = d['programInfo']
if isinstance(pi, list):
    pi = pi[0] if pi else {}
for k, v in pi.items():
    if v and not isinstance(v, (dict, list)):
        print('INFO', k, '=', txt(v)[:400])
print('STRUCT', txt(json.dumps(d['programstructure'], ensure_ascii=False))[:2500])
print('CERTS', txt(json.dumps(d['programindustrycertifications'], ensure_ascii=False))[:3000])
