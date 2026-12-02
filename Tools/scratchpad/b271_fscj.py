# -*- coding: utf-8 -*-
"""Batch 271: full FSCJ Coursedog records (description, hours, requisites, programmes, outcomes) for given codes."""
import io, json, sys
sys.path.insert(0, 'scratchpad')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
import coursedog
key = sys.argv[1]
for code in sys.argv[2:]:
    for c in coursedog.find(key, code):
        cf = c.get('customFields') or {}
        print('==', c.get('code'), '|', c.get('name'), '|', c.get('college'), '|', c.get('effectiveStartDate'),
              c.get('_id'))
        print('  credits', (c.get('credits') or {}).get('creditHours'), 'contact',
              (c.get('credits') or {}).get('contactHours'))
        print('  desc:', c.get('description'))
        for k, v in cf.items():
            if isinstance(v, (str, list)) and v and k not in ('rawCourseId',):
                s = json.dumps(v, ensure_ascii=False)
                print('  ', k, ':', s[:1500])
