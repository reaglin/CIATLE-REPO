"""Batch 260: does each id have a live guide, and what does the course page hold? (run from Tools/)"""
import sys
import requests

B = 'https://floridacourserepo.com/api/v1/courses/'
for c in sys.argv[1:]:
    g = requests.get(B + c + '/guide', timeout=30)
    k = requests.get(B + c, timeout=30)
    gd = g.json().get('data') if g.status_code == 200 else None
    kd = k.json().get('data') if k.status_code == 200 else None
    print('%-10s guide %s %s | course %s | %s | cr %s ch %s | offerings %s' % (
        c, g.status_code, (gd or {}).get('title', '')[:60], k.status_code,
        (kd or {}).get('title'), (kd or {}).get('creditHours'), (kd or {}).get('contactHours'),
        len((kd or {}).get('offerings') or [])))
