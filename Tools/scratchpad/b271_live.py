# -*- coding: utf-8 -*-
"""Batch 271: live course records, offerings and whether a guide is live."""
import io, sys, requests
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
B = 'https://floridacourserepo.com/api/v1/courses/'
for c in sys.argv[1:]:
    d = (requests.get(B + c, timeout=20).json().get('data') or {})
    g = requests.get(B + c + '/guide', timeout=20).status_code
    print('==', c, 'guide', g, {k: d.get(k) for k in ('title', 'stateTitle', 'creditHours', 'contactHours')})
    for o in d.get('offerings') or []:
        print('    ', o.get('institution'), '|', o.get('title'), '|', o.get('credits'), '|', o.get('clockHours'))
