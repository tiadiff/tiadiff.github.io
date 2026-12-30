"""Looks for mistakes in the pages made by build.py: broken links, languages that do not point to each other, wrong data.

    python check.py            checks _site
    python check.py --links    also opens every address outside the site
"""

import json
import re
import sys
import urllib.error
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser

from build import BASE, ROOT

SITE = ROOT / "_site"
ELSEWHERE = ("/dread-light/",)  # Published by other repositories, on the same address


class Page(HTMLParser):
    """Collects what has to be checked."""

    def __init__(self, path):
        super().__init__()
        self.path = path
        self.address = "/" + path.relative_to(SITE).as_posix().removesuffix("index.html")
        self.source = path.read_text(encoding="utf-8")
        self.title, self.words = "", ""
        self.meta, self.alternates, self.data = {}, {}, []
        self.links, self.files, self.ids, self.images = [], [], [], []
        self.canonical = self.language = self.inside = None
        self.headings = Counter()
        self.feed(self.source)

    def handle_starttag(self, tag, pairs):
        values = dict(pairs)
        self.inside = tag if tag in ("title", "script", "style") else self.inside
        if tag == "script" and values.get("type") == "application/ld+json":
            self.inside = "data"
        if "id" in values:
            self.ids.append(values["id"])
        if tag == "html":
            self.language = values.get("lang")
        elif tag == "meta" and ("name" in values or "property" in values):
            self.meta[values.get("name") or values["property"]] = values.get("content", "")
        elif tag == "link" and values.get("rel") == "canonical":
            self.canonical = values["href"]
        elif tag == "link" and values.get("rel") == "alternate":
            self.alternates[values["hreflang"]] = values["href"]
        elif tag == "link" or (tag == "script" and "src" in values):
            self.files.append(values.get("href") or values["src"])
        elif tag == "a" and "href" in values:
            self.links.append(values["href"])
        elif tag == "img":
            self.images.append(values)
        elif re.fullmatch("h[1-6]", tag):
            self.headings[tag] += 1

    def handle_endtag(self, tag):
        self.inside = None if tag in ("title", "script", "style") else self.inside

    def handle_data(self, text):
        if self.inside == "title":
            self.title += text
        elif self.inside == "data":
            self.data.append(text)
        elif self.inside is None:
            self.words += text


def exists(address):
    """Whether an address of this site leads to a file."""
    if address.startswith(ELSEWHERE):
        return True
    target = SITE / address.lstrip("/")
    return target.is_file() or (address.endswith("/") and (target / "index.html").is_file())


def check(page, pages):
    """The mistakes of a page."""
    if page.headings["h1"] != 1:
        yield f"{page.headings['h1']} first headings"
    if not 20 <= len(page.title) <= 70:
        yield f"title of {len(page.title)} characters"
    if not 80 <= len(page.meta.get("description", "")) <= 165:
        yield f"description of {len(page.meta.get('description', ''))} characters"
    if page.canonical != BASE + page.address:
        yield f"canonical address {page.canonical}"
    if not page.language:
        yield "no language"
    for left in re.findall(r"\{[a-z_]+\}", re.sub(r'data-version="[^"]*"', "", page.source)):
        yield f"{left} was not replaced"
    for repeated in (name for name, times in Counter(page.ids).items() if times > 1):
        yield f"the identifier {repeated} is used more than once"
    for text in page.data:
        json.loads(text)

    picture = page.meta.get("og:image", "")
    if not exists(picture.removeprefix(BASE)):
        yield f"missing picture {picture}"
    for values in page.images:
        if "alt" not in values or "width" not in values or not exists(values["src"]):
            yield f"picture without text, size or file: {values.get('src')}"
    for file in page.files:
        if not exists(file):
            yield f"missing file {file}"
    for link in page.links:
        address, _, anchor = link.partition("#")
        if link.startswith(("http:", "https:", "mailto:")):
            continue
        if address and not exists(address):
            yield f"broken link {link}"
        target = pages.get(address or page.address)
        if anchor and target and anchor not in target.ids:
            yield f"{link} leads to a place that does not exist"

    for language, address in page.alternates.items():
        other = pages.get(address.removeprefix(BASE))
        if other is None:
            yield f"the {language} version {address} does not exist"
        elif BASE + page.address not in other.alternates.values():
            yield f"the {language} version does not point back"
        elif language != "x-default" and other.language[:2] != language[:2]:
            yield f"the {language} version is in {other.language}"
    if page.alternates and page.alternates.get("x-default") is None:
        yield "no version for the other languages"


def open_address(address):
    """None if a page of another site answers, the problem otherwise."""
    request = urllib.request.Request(address, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/140 Safari/537.36"})
    try:
        with urllib.request.urlopen(request, timeout=30):
            return None
    except urllib.error.HTTPError as problem:
        return None if problem.code in (403, 429) else problem.code  # Some sites do not answer to programs
    except Exception as problem:
        return problem


def missing_sitemaps(robots):
    """Both sites share this host, so crawlers need both maps in the root robots.txt."""
    required = {f"{BASE}/sitemap.xml", f"{BASE}/dread-light/sitemap.xml"}
    listed = set(re.findall(r"^Sitemap:[ \t]*(\S+)", robots, re.IGNORECASE | re.MULTILINE))
    return sorted(required - listed)


def main():
    pages = {page.address: page for page in (Page(path) for path in sorted(SITE.rglob("index.html")))}
    problems = [f"{address}: {problem}" for address, page in pages.items() for problem in check(page, pages)]

    for name, values in (("title", [page.title for page in pages.values()]), ("description", [page.meta.get("description") for page in pages.values()])):
        problems += [f"the {name} is used more than once: {value}" for value, times in Counter(values).items() if times > 1]
    listed = set(re.findall(r"<loc>([^<]+)</loc>", (SITE / "sitemap.xml").read_text(encoding="utf-8")))
    problems += [f"not the same in the sitemap: {address}" for address in listed ^ {BASE + address for address in pages}]

    robots = (SITE / "robots.txt").read_text(encoding="utf-8")
    problems += [f"missing sitemap in robots.txt: {url}" for url in missing_sitemaps(robots)]

    outside = sorted({link.partition("#")[0] for page in pages.values() for link in page.links if link.startswith("http")})
    if "--links" in sys.argv:
        with ThreadPoolExecutor(8) as workers:
            problems += [f"{address}: {problem}" for address, problem in zip(outside, workers.map(open_address, outside)) if problem]

    print("\n".join(problems) or f"{len(pages)} pages, no mistakes")
    sys.exit(bool(problems))


if __name__ == "__main__":
    main()
