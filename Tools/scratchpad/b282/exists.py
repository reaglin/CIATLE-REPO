import json, sys, urllib.request
B = "https://floridacourserepo.com/api/v1/courses/"
for c in sys.argv[1:]:
    out = []
    for suffix in ('', '/guide'):
        try:
            with urllib.request.urlopen(B + c + suffix, timeout=30) as r:
                d = json.loads(r.read())['data']
                out.append('200' + ((' ' + d.get('title', '')) if suffix == '' else ''))
        except urllib.error.HTTPError as e:
            out.append(str(e.code))
    print(c, '| course', out[0], '| guide', out[1])
