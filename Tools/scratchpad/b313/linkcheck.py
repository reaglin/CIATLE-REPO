# -*- coding: utf-8 -*-
"""Batch 313: request every link in the ten drafts (outside links, and course pages on the site).  python scratchpad/b313/linkcheck.py  (from Tools/)"""
import collections
import io
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit

import requests

sys.stdout.reconfigure(encoding='utf-8')
IDS = 'CIS4200 CIS4253 CIS4365 CIS4364 CIS4203 CIS2352 CIS2381 CIS1531 CIS2350 CIS2772'.split()
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
hosts = collections.defaultdict(set)
for i in IDS:
    h = json.load(io.open('drafts/%s_guide.json' % i, encoding='utf-8'))['html_content']
    for u in re.findall(r'href="([^"]+)"', h):
        u = 'https://floridacourserepo.com' + u if u.startswith('/') else u
        hosts[urlsplit(u).netloc].add(u)


def run(us):
    out = []
    for u in sorted(us):
        try:
            r = requests.get(u, headers=H, timeout=20)
            t = re.search(r'<title[^>]*>(.*?)</title>', r.text, re.S)
            out.append((r.status_code, u, re.sub(r'\s+', ' ', t.group(1)).strip()[:70] if t else None))
        except Exception as e:  # noqa: BLE001
            out.append(('ERR', u, str(e)[:80]))
    return out


n = 0
with ThreadPoolExecutor(12) as ex:
    for res in ex.map(run, hosts.values()):
        for s, u, t in res:
            n += 1
            if s != 200 or 'floridacourserepo' not in u:
                print(s, u, '|', t)
print(n, 'links checked')
