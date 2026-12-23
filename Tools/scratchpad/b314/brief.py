# -*- coding: utf-8 -*-
"""Batch 314: one short line per saved outside page: title, plus the text around a keyword.  python scratchpad/b314/brief.py [FILTER]  (from Tools/)"""
import hashlib
import html
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
P = 'scratchpad/b314/pages/p_'
KEYS = {'csrc': r'Date Published', '1800': 'Date Published', 'mas.owasp': 'MASVS', 'mobile-top': 'M1', 'source.android': 'Android incorporates|security', 'support.apple': 'Apple Platform Security',
        'seedsec': r'labs? ', 'OSTEP': 'free', 'cis-benchmarks': 'Benchmarks', 'selinux': 'SELinux', 'LSM': 'Linux Security Module', 'comptia': r'220-1\d+|V15|retire',
        'AnnualReport': r'20\d\d IC3|losses', '2025_IC3': r'losses', 'ccips': 'Computer Crime', '1030': 'exceeds authorized', 'budapest': 'Convention', '817.568': 'Criminal use',
        '784.048': 'Stalking', '19-783': 'authorized access', '16-402': 'cell-site', '13-132': 'warrant', '33-3021': 'Investigators|Detectives', '15-123': 'Specialists',
        'picoctf': 'free', '6-858': 'course', 'Centers-of': 'designat', 'windows': 'Windows', 'fbi': 'IC3', 'virtualbox': 'open.source', 'mobile/': 'Mobile Matrix'}
flt = sys.argv[1] if len(sys.argv) > 1 else ''
for u in io.open('scratchpad/b314/u2.txt', encoding='utf-8').read().split():
    if flt and flt not in u:
        continue
    b = P + hashlib.md5(u.encode()).hexdigest()[:8]
    if os.path.exists(b + '.pdf'):
        print('PDF ', u, os.path.getsize(b + '.pdf'))
        continue
    if not os.path.exists(b + '.html'):
        print('NONE', u)
        continue
    s = io.open(b + '.html', encoding='utf-8', errors='replace').read()
    ti = re.search(r'<title[^>]*>(.*?)</title>', s, re.S)
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
    k = next((v for q, v in KEYS.items() if q in u), 'the')
    ms = list(re.finditer(k, t))
    m = ms[min(1, len(ms) - 1)] if ms else None
    print('%6d %s | %s\n       %s' % (len(s), u, html.unescape(ti.group(1)).strip()[:80] if ti else None, t[max(0, m.start() - 60):m.start() + 330] if m else 'NO KEY'))
