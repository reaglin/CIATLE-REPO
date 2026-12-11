"""PlusBooks as Course Resources on floridacourserepo.com (portfolio rule, Ron, 2026-12-11).

Ron: "The PlusBooks are resources for a large number of courses in the FloridaCourseRepo.com - these should
be added in every case as a resource on the site whenever they can be used as a resource."

The list of books and courses is plusbooks.json (next to this file):
  mapped  - the courses the book follows (its outcome map): listed with the book's summary
  related - other courses its content serves: the summary opens with
            "Developed for <developedFor> with application to this course." (APPROVAL_RULES.md)

Commands (run from Tools/ or Tools/resources/):
  python resources/plusbook_listings.py check            report gaps; exit 1 if any (no login needed)
  python resources/plusbook_listings.py apply [--book NAME] [--dry-run]
                                                         list every missing course; remove retired links
  python resources/plusbook_listings.py check --report   also write logs/plusbook-listings-<date>.txt

check reports, per book:
  - courses in plusbooks.json with no active listing of the book's page
  - courses in the book's outcome map (repos/<repo>/content/*/outcome-map.json) missing from plusbooks.json
  - a PlusBook repo (has content/*/outcome-map.json) with no entry in plusbooks.json
  - retired links still active
Credentials for apply: REPO_ADMIN_EMAIL / REPO_ADMIN_PASSWORD in Tools/.env (as review_resources.py).
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import json
import os
import sys

import requests

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
TOOLS_DIR = os.path.dirname(SCRIPT_DIR)
REPOS_DIR = os.path.abspath(os.path.join(TOOLS_DIR, "..", ".."))
DATA = os.path.join(SCRIPT_DIR, "plusbooks.json")
BASE = os.environ.get("REPO_BASE_URL", "https://floridacourserepo.com")
NOTE = "Developed for {course} with application to this course. "


def load_env() -> None:
    try:
        from dotenv import load_dotenv
    except ImportError:
        return
    load_dotenv(os.path.join(TOOLS_DIR, ".env"))
    load_dotenv(os.path.join(SCRIPT_DIR, ".env"))


def get(session: requests.Session, path: str, **params):
    r = session.get(f"{BASE}{path}", params=params, timeout=60)
    r.raise_for_status()
    body = r.json()
    if not body.get("success"):
        raise RuntimeError(f"GET {path}: {body.get('error')}")
    return body["data"]


def active_listings(session, url: str) -> dict[str, dict]:
    """courseId -> listing, for the active listings of one link."""
    return {x["courseId"].upper(): x for x in get(session, "/api/v1/resources", url=url)
            if str(x.get("status", "")).lower() == "active"}


def outcome_map_courses(repo: str) -> list[str] | None:
    files = glob.glob(os.path.join(REPOS_DIR, repo, "content", "*", "outcome-map.json"))
    if not files:
        return None
    with open(files[0], encoding="utf-8") as f:
        return [c["code"].upper() for c in json.load(f).get("courses", []) if c.get("code")]


def wanted(book: dict) -> dict[str, str]:
    """courseId -> summary for that course."""
    out = {c.upper(): book["summary"] for c in book["mapped"]}
    for c in book["related"]:
        out.setdefault(c.upper(), NOTE.format(course=book["developedFor"]) + book["summary"])
    return out


def check(session, data, only=None) -> list[str]:
    gaps = []
    known_repos = {b["repo"].lower() for b in data["books"]}
    for b in data["books"]:
        if only and b["name"].lower() != only.lower():
            continue
        listed = active_listings(session, b["url"])
        missing = sorted(set(wanted(b)) - set(listed))
        if missing:
            gaps.append(f"{b['name']}: not listed on {len(missing)} course(s): {' '.join(missing)}")
        om = outcome_map_courses(b["repo"])
        if om is not None:
            import re
            new = [c for c in om if re.fullmatch(r"[A-Z]{3}\d{4}[A-Z]?", c) and c not in set(b["mapped"]) | set(b["related"])]
            if new:
                gaps.append(f"{b['name']}: in its outcome map but not in plusbooks.json: {' '.join(new)}")
        print(f"{b['name']:<28} listed {len(set(wanted(b)) & set(listed)):>3} / {len(wanted(b)):>3}"
              + ("" if om is not None else "   (no outcome map on this machine)"))
    if not only:
        for f in glob.glob(os.path.join(REPOS_DIR, "*", "content", "*", "outcome-map.json")):
            repo = os.path.relpath(f, REPOS_DIR).split(os.sep)[0]
            if repo.lower() not in known_repos:
                gaps.append(f"{repo}: a PlusBook with an outcome map and no entry in plusbooks.json")
        for r in data.get("retired", []):
            still = active_listings(session, r["url"])
            if still:
                gaps.append(f"retired link still active on {' '.join(sorted(still))}: {r['url']}")
    return gaps


def login(session) -> None:
    load_env()
    email, pw = os.environ.get("REPO_ADMIN_EMAIL"), os.environ.get("REPO_ADMIN_PASSWORD")
    if not email or not pw:
        sys.exit("REPO_ADMIN_EMAIL and REPO_ADMIN_PASSWORD are required (Tools/.env).")
    r = session.post(f"{BASE}/api/v1/auth/login", json={"email": email, "password": pw}, timeout=60)
    if r.status_code != 200:
        sys.exit(f"Login failed (HTTP {r.status_code}).")
    session.headers["Authorization"] = "Bearer " + r.json()["data"]["accessToken"]


def apply(session, data, only=None, dry=False) -> int:
    if not dry:
        login(session)
    failures = 0
    for b in data["books"]:
        if only and b["name"].lower() != only.lower():
            continue
        want = wanted(b)
        listed = active_listings(session, b["url"])
        todo = [c for c in want if c not in listed]
        if not todo:
            print(f"{b['name']}: nothing to add")
            continue
        print(f"{b['name']}: adding {len(todo)} course(s): {' '.join(todo)}")
        if dry:
            continue
        default = b["summary"]
        for i in range(0, len(todo), 100):
            chunk = todo[i:i + 100]
            body = {"url": b["url"], "title": b["title"], "summary": default,
                    "courses": [{"courseId": c} if want[c] == default else {"courseId": c, "summary": want[c]}
                                for c in chunk]}
            r = session.post(f"{BASE}/api/v1/resources", json=body, timeout=120)
            res = r.json()
            if r.status_code >= 300 or not res.get("success"):
                failures += 1
                print(f"  FAILED (HTTP {r.status_code}): {res.get('error')}")
                continue
            results = res["data"].get("results", []) if isinstance(res["data"], dict) else []
            bad = [x for x in results if str(x.get("outcome", "")).lower() not in ("created", "updated")]
            if bad:
                failures += 1
                print(f"  not listed: {bad}")
    for r in ([] if only else data.get("retired", [])):
        for course, listing in active_listings(session, r["url"]).items():
            print(f"retired link on {course}: marking removed ({r['why']})")
            if not dry:
                x = session.patch(f"{BASE}/api/v1/resources/{listing['id']}", json={"status": "removed"}, timeout=60)
                if x.status_code >= 300:
                    failures += 1
                    print(f"  FAILED (HTTP {x.status_code}): {x.text[:200]}")
    return failures


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["check", "apply"])
    ap.add_argument("--book", help="one book by name, e.g. PLC+")
    ap.add_argument("--dry-run", action="store_true", help="apply: show what would be sent")
    ap.add_argument("--report", action="store_true", help="check: also write logs/plusbook-listings-<date>.txt")
    a = ap.parse_args()
    with open(DATA, encoding="utf-8") as f:
        data = json.load(f)
    s = requests.Session()
    s.headers["User-Agent"] = "fcr-plusbook-listings"
    if a.command == "apply":
        sys.exit(1 if apply(s, data, a.book, a.dry_run) else 0)
    gaps = check(s, data, a.book)
    text = "\n".join(gaps) if gaps else "No gaps: every PlusBook is listed for every course in plusbooks.json."
    print("\n" + text)
    if a.report:
        os.makedirs(os.path.join(TOOLS_DIR, "logs"), exist_ok=True)
        path = os.path.join(TOOLS_DIR, "logs", f"plusbook-listings-{dt.date.today():%Y-%m-%d}.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"PlusBook listings check, {dt.datetime.now():%Y-%m-%d %H:%M}\n\n{text}\n")
        print(f"Report: {path}")
    sys.exit(1 if gaps else 0)


if __name__ == "__main__":
    main()
