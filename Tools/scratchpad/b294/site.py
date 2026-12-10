import json, sys, urllib.request
for c in sys.argv[1:]:
    try:
        d = json.load(urllib.request.urlopen(f"https://floridacourserepo.com/api/v1/courses/{c}/offerings"))['data']
    except Exception as e:
        print('==', c, 'ERR', e); continue
    print('==', c, '|', d.get('title'), '|', d.get('stateTitle'), d.get('creditHours'), d.get('contactHours'), 'guide' , d.get('hasGuide'))
    for o in d.get('offerings', []):
        print('   ', o.get('institution'), '|', o.get('institutionName'), '|', o.get('title'), o.get('credits'), o.get('clockHours'), o.get('isActive'))
