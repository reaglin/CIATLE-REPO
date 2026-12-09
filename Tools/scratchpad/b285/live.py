"""Batch 285: confirm guides are live and show the request queue.  python -I scratchpad/b285/live.py ID ..."""
import json
import sys
import urllib.request

B = 'https://floridacourserepo.com/api/v1/'


def get(p):
    with urllib.request.urlopen(B + p, timeout=40) as r:
        return json.load(r)['data']


for c in sys.argv[1:]:
    try:
        d = get('courses/%s/guide' % c)
        print(c, '|', d['title'], '|', d['credits'], 'cr |', d['contactHours'], 'h |', len(d.get('htmlContent') or ''), 'chars')
    except Exception as e:
        print(c, 'ERROR', e)
q = get('queue/guides?status=waiting')
print('waiting', q['waiting'], [i['courseId'] for i in q['items']])
