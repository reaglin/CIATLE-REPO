import json, sys, urllib.request
for c in sys.argv[1:]:
    d = json.load(urllib.request.urlopen("https://floridacourserepo.com/api/v1/courses/%s/guide" % c))['data']
    print(c, d.get('title'), d.get('credits'), d.get('contactHours'), len(d.get('htmlContent') or ''))
