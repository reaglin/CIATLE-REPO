# -*- coding: utf-8 -*-
"""Batch 267: fetch pages and show the text around a pattern.

    python scratchpad/b267_grep.py "<regex>" URL [URL ...]      (run from Tools/)
"""
import html
import io
import re
import sys

import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
pat = re.compile(sys.argv[1])
for u in sys.argv[2:]:
    try:
        r = requests.get(u, headers={'User-Agent': 'Mozilla/5.0'}, timeout=60)
    except Exception as e:  # noqa: BLE001
        print('##', u, 'ERR', e)
        continue
    t = re.sub(r'(?s)<script.*?</script>|<style.*?</style>', '', r.text)
    t = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', t)).split())
    hits = [t[max(0, m.start() - 150):m.start() + 250] for m in pat.finditer(t)]
    print('##', u, r.status_code, len(t), 'hits', len(hits), '| title:', t[:100])
    for h in hits[:3]:
        print('   ..', h)
