import sys, json, urllib.request

BASE = "https://floridacourserepo.com/api/v1"


def get(url):
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return r.status, r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


for c in sys.argv[1:]:
    s, body = get(f"{BASE}/courses/{c}")
    print("==", c, s)
    print(body[:1500])
    s, body = get(f"{BASE}/courses/{c}/guide")
    print("guide", s, len(body))
print("== queue")
s, body = get(f"{BASE}/queue/guides?status=waiting")
print(body[:4000])
