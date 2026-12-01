# -*- coding: utf-8 -*-
"""Batch 263: print statewide (SCNS) records for course ids from the sw_<PFX>.csv files.

    python scratchpad/b263_sw.py MAC2281 STA3032 ...
"""
import io
import sys

sys.path.insert(0, 'scratchpad')
import scns  # noqa: E402

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
ids = [a.upper() for a in sys.argv[1:]]
shown = False
for pfx in sorted({i[:3] for i in ids}):
    rows = scns.read_report_csv('scratchpad/sw_%s.csv' % pfx)
    if not shown:
        print('COLUMNS:', list(rows[0].keys()))
        shown = True
    for r in rows:
        blob = ' '.join(str(v) for v in r.values())
        for i in ids:
            if i[:3] != pfx:
                continue
            num = i[3:7]
            if r.get('ID_Century', '').startswith(num[1:]) or num[1:] in blob[:80]:
                lvl = r.get('ID_Level') or ''
                if lvl and lvl != num[0] and lvl != 'X':
                    continue
                print('=====', i, '|', {k: v for k, v in r.items() if v and len(str(v)) < 200})
                for k, v in r.items():
                    if v and len(str(v)) >= 200:
                        print('  ', k, ':', v)
