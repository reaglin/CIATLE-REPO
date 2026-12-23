# -*- coding: utf-8 -*-
"""Batch 313: fetch URLs (hosts in parallel, one request at a time per host) into scratchpad/b313/pages; print text windows.
    python scratchpad/b313/fetch.py [KEY=<regex>] [N=<n>] [W=<width>] URL|@listfile ...   (from Tools/)"""
import collections
import hashlib
import html
import io
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit

import requests

sys.stdout.reconfigure(encoding='utf-8')
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
D = 'scratchpad/b313/pages'
os.makedirs(D, exist_ok=True)
OPT = {'KEY': r'CIS ?-?(4200|4253|4365|4364|4203|2352|2381|1531|2350|2772)', 'N': '2', 'W': '1200'}
urls = []
for a in sys.argv[1:]:
    if a.startswith('@'):
        urls += open(a[1:], encoding='utf-8').read().split()
    elif re.match(r'(KEY|N|W)=', a):
        k, _, v = a.partition('=')
        OPT[k] = v
    else:
        urls.append(a)
N, W = int(OPT['N']), int(OPT['W'])


def one(u):
    try:
        r = requests.get(u, headers=H, timeout=20, allow_redirects=True)
    except Exception as e:  # noqa: BLE001
        return 'ERR %s %s' % (u, str(e)[:120])
    pdf = r.content[:4] == b'%PDF'
    name = 'p_' + hashlib.md5(u.encode()).hexdigest()[:8] + ('.pdf' if pdf else '.html')
    with open(os.path.join(D, name), 'wb') as f:
        f.write(r.content)
    out = ['== %s %d %s %s' % (r.status_code, len(r.content), name, r.url)]
    if pdf:
        import pypdf
        t = ' '.join((p.extract_text() or '') for p in pypdf.PdfReader(io.BytesIO(r.content)).pages[:40])
    else:
        ti = re.search(r'<title[^>]*>(.*?)</title>', r.text, re.S)
        out.append('   title: %s' % (html.unescape(ti.group(1)).strip()[:120] if ti else None))
        t = re.sub(r'<script.*?</script>|<style.*?</style>', '', r.text, flags=re.S)
        t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    t = re.sub(r'\s+', ' ', t)
    last, n = -W, 0
    for m in re.finditer(OPT['KEY'], t, re.I):
        if m.start() < last + W:
            continue
        out.append('   ... ' + t[max(0, m.start() - 80):m.start() + W])
        last, n = m.start(), n + 1
        if n >= N:
            break
    return '\n'.join(out)


hosts = collections.OrderedDict()
for u in urls:
    hosts.setdefault(urlsplit(u).netloc, []).append(u)
with ThreadPoolExecutor(12) as ex:
    for res in ex.map(lambda us: '\n'.join(one(u) for u in us), hosts.values()):
        print(res, flush=True)
