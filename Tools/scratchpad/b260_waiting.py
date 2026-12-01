import json, requests
r = requests.get('https://floridacourserepo.com/api/v1/queue/guides', params={'status': 'waiting'}, timeout=30)
d = r.json()['data']
items = d.get('items', d) if isinstance(d, dict) else d
for i in items:
    print(i.get('rank'), i.get('courseId'), '|', i.get('title'), '| req', i.get('requestCount'), '| listed', i.get('isListed'), '| guide', i.get('hasGuide'), '|', i.get('firstRequestedUtc'))
