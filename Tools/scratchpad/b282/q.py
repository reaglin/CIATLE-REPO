import json, sys, urllib.request
B = "https://floridacourserepo.com"
def get(p):
    try:
        with urllib.request.urlopen(B + p, timeout=60) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
for p in sys.argv[1:]:
    s, t = get(p)
    print(p, s)
    print(t[:4000])
