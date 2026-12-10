import sys, urllib.request, json
for c in sys.argv[1:]:
    try:
        d = json.load(urllib.request.urlopen("https://floridacourserepo.com/api/v1/courses/%s" % c))['data']
        g = urllib.request.urlopen("https://floridacourserepo.com/api/v1/courses/%s/guide" % c).status
        print(c, 'OK', d['title'], 'guide', g)
    except Exception as e:
        print(c, 'NO', str(e)[:40])
