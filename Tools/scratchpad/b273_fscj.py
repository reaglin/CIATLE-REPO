# -*- coding: utf-8 -*-
"""Batch 273: FSCJ Coursedog outcomes and topic outline (hours per unit) as plain text.

    python scratchpad/b273_fscj.py ETS1680C ETS1681C      (run from Tools/)
"""
import io
import re
import sys

sys.path.insert(0, 'scratchpad')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
import coursedog  # noqa: E402

for code in sys.argv[1:]:
    for c in coursedog.find('fscj', code):
        cf = c.get('customFields') or {}
        print('==', code, c.get('_id'), c.get('courseGroupId'), c.get('effectiveStartDate'))
        print(' OUT:')
        for o in cf.get('4NUhC') or []:
            print('  -', o.get('iIl3l'))
        print(' OUTLINE:')
        for u in cf.get('jz9Ff') or []:
            t = re.sub(r'\|+', '|', re.sub(r'<[^>]+>', '|', u.get('TN5C3', '')))
            print('  [%s h]' % u.get('DuLEo'), t[:1000])
