# -*- coding: utf-8 -*-
"""Batch 313: compare each live guide with its draft, and count what is still waiting.  python scratchpad/b313/verify.py  (from Tools/)"""
import io
import json
from concurrent.futures import ThreadPoolExecutor

import requests

IDS = 'CIS4200 CIS4253 CIS4365 CIS4364 CIS4203 CIS2352 CIS2381 CIS1531 CIS2350 CIS2772'.split()
B = 'https://floridacourserepo.com/api/v1/'


def one(i):
    r = requests.get(B + 'courses/%s/guide' % i, timeout=25)
    d = r.json().get('data') or {}
    live = d.get('htmlContent') or d.get('html_content') or ''
    draft = json.load(io.open('drafts/%s_guide.json' % i, encoding='utf-8'))['html_content']
    return i, r.status_code, d.get('title'), len(live), len(draft), 'SAME' if live.strip() == draft.strip() else 'DIFFERS'


with ThreadPoolExecutor(5) as ex:
    for x in ex.map(one, IDS):
        print(*x)
for s in ('waiting', 'onhold'):
    r = requests.get(B + 'queue/guides?status=' + s, timeout=25)
    print(s, r.status_code, r.text[:400])
