"""Tells Bing, Yandex and the other engines of IndexNow which pages have changed. Google does not take part in it.

    python indexnow.py         the pages of _site whose text has changed today
    python indexnow.py --all   all of them

The file with the key, in static, proves that the request comes from who owns the site.
"""

import json
import re
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

from build import BASE, ROOT

SERVICE = "https://api.indexnow.org/indexnow"


def main():
    key = next(path.stem for path in (ROOT / "static").glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", path.stem))
    sitemap = (ROOT / "_site/sitemap.xml").read_text(encoding="utf-8")
    pages = re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", sitemap)
    if "--all" not in sys.argv:
        pages = [(address, changed) for address, changed in pages if changed == date.today().isoformat()]
    if not pages:
        print("No page has changed today")
        return

    body = {"host": BASE.removeprefix("https://"), "key": key, "keyLocation": f"{BASE}/{key}.txt", "urlList": [address for address, _ in pages]}
    request = urllib.request.Request(SERVICE, json.dumps(body).encode(), {"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(request, timeout=30) as answer:
            print(f"{len(pages)} pages sent, answer {answer.status}")
    except urllib.error.HTTPError as problem:
        # The site is already published: search engines will find the change by themselves, only later.
        print(f"IndexNow has refused the pages: {problem.code} {problem.read().decode(errors='replace')[:300]}")


if __name__ == "__main__":
    main()
