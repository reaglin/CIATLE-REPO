"""Batch 311: check which related courses are listed on the site."""
import json, sys, urllib.request

for c in sys.argv[1:]:
    try:
        with urllib.request.urlopen(f"https://floridacourserepo.com/api/v1/courses/{c}", timeout=30) as r:
            d = json.load(r).get("data") or {}
        offs = d.get("offerings") or []
        print(c, "|", d.get("title"), "| cr", d.get("creditHours"), "| offerings",
              [(o.get("institution"), o.get("credits")) for o in offs], "| keys", [k for k in d if "uide" in k],
              {k: d[k] for k in d if "uide" in k.lower()})
    except Exception as e:
        print(c, "ERROR", e)
