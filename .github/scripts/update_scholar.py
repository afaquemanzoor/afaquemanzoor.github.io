"""Fetch citation statistics from Google Scholar and save them to _data/scholar.json.

Runs daily from .github/workflows/scholar.yml.
1. If a SERPAPI_KEY secret is set, it uses SerpApi (reliable, free plan is enough).
2. Otherwise it tries the scholarly library directly, with a time limit,
   because Google Scholar often blocks automated requests from GitHub.
If nothing works, it exits without changes, so the website keeps the last good numbers.
"""
import datetime
import json
import os
import signal
import sys
import urllib.parse
import urllib.request

AUTHOR_ID = "6_jyXuMAAAAJ"
OUT = "_data/scholar.json"
PROFILE = f"https://scholar.google.com/citations?user={AUTHOR_ID}"


def from_serpapi(key):
    url = "https://serpapi.com/search.json?" + urllib.parse.urlencode(
        {"engine": "google_scholar_author", "author_id": AUTHOR_ID, "hl": "en", "api_key": key})
    with urllib.request.urlopen(url, timeout=60) as r:
        d = json.load(r)
    table = d["cited_by"]["table"]
    def pick(name):
        row = next(t[name] for t in table if name in t)
        recent = next((v for k, v in row.items() if k != "all"), 0)
        return row.get("all", 0), recent
    c, c5 = pick("citations")
    h, h5 = pick("h_index")
    i, i5 = pick("i10_index")
    per_year = {str(g["year"]): g["citations"] for g in d["cited_by"].get("graph", [])}
    return c, c5, h, h5, i, i5, per_year


def from_scholarly():
    def stop(signum, frame):
        raise TimeoutError("Google Scholar did not answer in time")
    signal.signal(signal.SIGALRM, stop)
    signal.alarm(180)
    from scholarly import scholarly
    a = scholarly.search_author_id(AUTHOR_ID)
    a = scholarly.fill(a, sections=["basics", "indices", "counts"])
    signal.alarm(0)
    per_year = {str(k): v for k, v in sorted(a.get("cites_per_year", {}).items())}
    return (a.get("citedby", 0), a.get("citedby5y", 0), a.get("hindex", 0), a.get("hindex5y", 0),
            a.get("i10index", 0), a.get("i10index5y", 0), per_year)


result = None
key = os.environ.get("SERPAPI_KEY", "").strip()
if key:
    try:
        result = from_serpapi(key)
        print("Got numbers from SerpApi.")
    except Exception as exc:
        print(f"SerpApi did not work: {exc}")
if result is None:
    try:
        result = from_scholarly()
        print("Got numbers directly from Google Scholar.")
    except Exception as exc:
        print(f"Could not reach Google Scholar this time: {exc}")

if not result or not result[0]:
    print("No new numbers; keeping the previous ones.")
    sys.exit(0)

c, c5, h, h5, i, i5, per_year = result
data = {
    "citations": c, "citations_recent": c5,
    "hindex": h, "hindex_recent": h5,
    "i10index": i, "i10index_recent": i5,
    "cites_per_year": per_year,
    "updated": datetime.date.today().isoformat(),
    "profile": PROFILE,
}
with open(OUT, "w") as f:
    json.dump(data, f, indent=2)
print(json.dumps(data, indent=2))
