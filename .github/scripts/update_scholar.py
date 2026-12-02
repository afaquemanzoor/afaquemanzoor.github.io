"""Fetch citation statistics from Google Scholar and save them to _data/scholar.json.

Runs daily from .github/workflows/scholar.yml. If Google Scholar blocks the request,
the script exits without changing anything, so the website keeps the last good numbers.
"""
import datetime
import json
import sys

AUTHOR_ID = "6_jyXuMAAAAJ"
OUT = "_data/scholar.json"

try:
    from scholarly import scholarly
    author = scholarly.search_author_id(AUTHOR_ID)
    author = scholarly.fill(author, sections=["basics", "indices", "counts"])
except Exception as exc:  # Scholar sometimes blocks automated requests
    print(f"Could not reach Google Scholar this time: {exc}")
    sys.exit(0)

if not author.get("citedby"):
    print("No citation data returned; keeping the previous numbers.")
    sys.exit(0)

data = {
    "citations": author.get("citedby", 0),
    "citations_recent": author.get("citedby5y", 0),
    "hindex": author.get("hindex", 0),
    "hindex_recent": author.get("hindex5y", 0),
    "i10index": author.get("i10index", 0),
    "i10index_recent": author.get("i10index5y", 0),
    "cites_per_year": {str(k): v for k, v in sorted(author.get("cites_per_year", {}).items())},
    "updated": datetime.date.today().isoformat(),
    "profile": f"https://scholar.google.com/citations?user={AUTHOR_ID}",
}

with open(OUT, "w") as f:
    json.dump(data, f, indent=2)
print(json.dumps(data, indent=2))
