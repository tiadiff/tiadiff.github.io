"""Looks for mistakes in the pages made by build.py: broken links, languages that do not point to each other, wrong data.

    python check.py            checks _site
    python check.py --downloads    compare the catalog with GitHub release and tree metadata (no downloads)
    python check.py --links        also check other external pages, skipping GitHub release archives and model files
"""

import json
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from importlib import import_module
from pathlib import Path
from urllib.parse import urldefrag, urljoin

from build import ALL_GUIDES, BASE, LANGUAGES, REPO, ROOT, destination
from content import auto, format_check, guide_extras, handbook, sparkx, sparkx_i7
from content.guides import APPS
from content.releases import megabytes, validated
from content.home import AUTO, FILTERS, GITHUB, ITALIAN, STANDALONE_PAGES, TOOLS

SITE = ROOT / "_site"
WEIGHTS = {"400", "600", "700", "800", "normal", "bold", "inherit"}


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
        self.canonical_count = 0
        self.canonical = self.language = self.inside = None
        self.sizes = {}
        self.models = {}
        self.scripts = []
        self.policy = ""
        self.headings = Counter()
        self.feed(self.source)

    def handle_starttag(self, tag, pairs):
        values = dict(pairs)
        self.inside = tag if tag in ("title", "script", "style") else self.inside
        if tag == "script" and values.get("type") == "application/ld+json":
            self.inside = "data"
        if tag == "meta" and values.get("http-equiv") == "Content-Security-Policy":
            self.policy = values.get("content", "")
        if tag == "script" and values.get("type") != "application/ld+json":
            self.scripts.append(values.get("src", "inline"))
        if "id" in values:
            self.ids.append(values["id"])
        if tag == "html":
            self.language = values.get("lang")
        elif tag == "meta" and ("name" in values or "property" in values):
            self.meta[values.get("name") or values["property"]] = values.get("content", "")
        elif tag == "link" and values.get("rel") == "canonical":
            self.canonical_count += 1
            self.canonical = values["href"]
        elif tag == "link" and values.get("rel") == "alternate":
            self.alternates[values["hreflang"]] = values["href"]
        elif tag == "link" or (tag == "script" and "src" in values):
            self.files.append(values.get("href") or values["src"])
        elif tag == "a" and "href" in values:
            self.links.append(values["href"])
            if "data-model-bytes" in values:
                self.models[values["href"]] = int(values["data-model-bytes"])
            if "data-bytes" in values:
                self.sizes[values["href"]] = int(values["data-bytes"])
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
    if address in STANDALONE_PAGES.values():
        return True
    target = SITE / address.lstrip("/")
    return target.is_file() or (address.endswith("/") and (target / "index.html").is_file())


def check(page, pages):
    """The mistakes of a page."""
    if page.headings["h1"] != 1:
        yield f"{page.headings['h1']} first headings"
    # Japanese and Korean convey the same information in fewer code points. Do not pad the snippets.
    compact = page.language in ("ja", "ko")
    if not (16 if compact else 20) <= len(page.title) <= 70:
        yield f"title of {len(page.title)} characters"
    if not (40 if compact else 80) <= len(page.meta.get("description", "")) <= 165:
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
        if (page.address, language, address) == ("/", "it", ITALIAN):
            continue  # Another site makes this page, and points back to the catalog from there
        other = pages.get(address.removeprefix(BASE))
        if other is None:
            yield f"the {language} version {address} does not exist"
        elif BASE + page.address not in other.alternates.values():
            yield f"the {language} version does not point back"
        elif language != "x-default" and other.language[:2] != language[:2]:
            yield f"the {language} version is in {other.language}"
    if page.alternates and page.alternates.get("x-default") is None:
        yield "no version for the other languages"


def check_search_routes(pages):
    """Keep HTML routes crawlable, unique and consistent with the main XML sitemap."""
    root = ET.parse(SITE / "sitemap.xml").getroot()
    alternates = {}
    for entry in root.findall("{*}url"):
        location = entry.findtext("{*}loc", "")
        if location in alternates:
            yield f"duplicate sitemap entry: {location}"
        links = entry.findall("{*}link")
        alternates[location] = {node.get("hreflang"): node.get("href") for node in links}
        if len(links) != len(alternates[location]):
            yield f"duplicate language in the sitemap for {location}"

    expected = {BASE + path for path in pages} | {BASE + path for path in STANDALONE_PAGES.values()}
    for location in sorted(expected ^ set(alternates)):
        yield f"not the same in the sitemap: {location}"
    for repo, path in STANDALONE_PAGES.items():
        if path != f"/{repo}/" or path in pages:
            yield f"{repo}: expected a distinct, case-sensitive project path"
        if path not in pages["/"].links or alternates.get(BASE + path):
            yield f"{repo}: expected a direct catalog link and no alternate languages"

    reached, pending = {"/"}, ["/"]
    while pending:
        current = pending.pop()
        for href in pages[current].links:
            absolute = urldefrag(urljoin(BASE + current, href)).url
            local = absolute.removeprefix(BASE)
            if absolute.startswith(BASE + "/") and local in pages and local not in reached:
                reached.add(local)
                pending.append(local)
    for path in sorted(set(pages) - reached):
        yield f"{path}: no HTML link path from home"

    for path, page in pages.items():
        if page.canonical_count != 1:
            yield f"{path}: expected one canonical URL"
        if page.alternates != alternates.get(page.canonical):
            yield f"{path}: language links in HTML and XML differ"
        if path.startswith("/librecodec/"):
            if set(page.alternates) != {*LANGUAGES, "x-default"}:
                yield f"{path}: incomplete language family"
            if page.alternates.get(page.language[:2]) != page.canonical:
                yield f"{path}: missing self-referential language link"
            if page.alternates.get("x-default") != page.alternates.get("en"):
                yield f"{path}: check the default language of this page family"
            for address in page.alternates.values():
                other = pages.get(address.removeprefix(BASE))
                if other is None or other.alternates != page.alternates:
                    yield f"{path}: conflicting or non-reciprocal language family"
                    break
        for key in ("robots", "googlebot"):
            if re.search(r"\b(noindex|none)\b", page.meta.get(key, ""), re.I):
                yield f"{path}: index restriction in {key} on a page listed in the sitemap"
        if re.search(r"<a\b[^>]*\bhref=[^>]*>\s*</a>", page.source, re.I):
            yield f"{path}: empty anchor in the generated HTML"
        graph = [item for block in page.data for item in json.loads(block)["@graph"]]
        sites = [obj for obj in graph if obj["@type"] == "WebSite"]
        if path == "/":
            if len(sites) != 1 or sites[0].get("url") != BASE + "/" or sites[0].get("name") != page.meta.get("og:site_name"):
                yield "the root WebSite and site name must agree"
            continue
        if sites:
            yield f"{path}: use the root site name, not a second WebSite for a directory"
        routes = [obj["itemListElement"] for obj in graph if obj["@type"] == "BreadcrumbList"]
        if len(routes) != 1 or len(routes[0]) < 2:
            yield f"{path}: expected a breadcrumb route"
            continue
        trail = routes[0]
        if trail[0]["item"] != BASE + "/" or trail[-1]["item"] != page.canonical:
            yield f"{path}: check breadcrumb endpoints"
        targets = {link.partition("#")[0] for link in page.links}
        for index, item in enumerate(trail, 1):
            href = item["item"].removeprefix(BASE)
            if href not in pages or not item["name"].strip() or index != item["position"]:
                yield f"{path}: inconsistent breadcrumb at position {index}"
            if index < len(trail) and href not in targets:
                yield f"{path}: missing navigation link to {href}"
        for article in (obj for obj in graph if obj["@type"] == "TechArticle"):
            if article.get("mainEntityOfPage") != page.canonical or not set(article.get("citation", [])) <= set(page.links):
                yield f"{path}: inconsistent article metadata or citations"


def check_catalog(pages):
    """Check the card index, routes and file choices without contacting any external service."""
    home = pages["/"]
    cards = re.findall(r'data-repo="([^"]+)"', home.source)
    tools = {tool.repo: tool for tool in TOOLS}
    if cards != list(tools) or len(TOOLS) != len(tools):
        yield "the catalog must have one card for each project"
    lists = [item for block in home.data for item in json.loads(block)["@graph"] if item["@type"] == "ItemList"]
    expected = [(n, tool.name, urljoin(BASE + "/", destination(tool))) for n, tool in enumerate(TOOLS, 1)]
    if len(lists) != 1 or lists[0].get("numberOfItems") != len(TOOLS):
        yield "expected one structured list with the visible catalog count"
    else:
        items = [(entry.get("position"), entry.get("name"), entry.get("url")) for entry in lists[0].get("itemListElement", [])]
        if items != expected:
            yield "structured project names, positions or links differ from the catalog"
    for repo, path in STANDALONE_PAGES.items():
        if repo not in tools or tools[repo].path != path:
            yield f"{repo}: missing standalone project or incorrect destination"
    if len({app["slug"] for app in APPS.values()}) != len(APPS):
        yield "setup guide slugs must be unique"
    groups = {key for key, label in FILTERS} - {"all"}
    for repo, tool in tools.items():
        if not tool.filters or set(tool.filters.split()) - groups:
            yield f"{repo}: missing or unknown category"
        if GITHUB + repo not in home.links or destination(tool) not in home.links:
            yield f"{repo}: the source or main link is missing"
    core = [link for link in home.links if "/releases/download/" in link]
    if len(core) != 1 or not re.fullmatch(
        re.escape(REPO) + r"/releases/download/[^/]+/HEVC-HEIC-and-More-LibreCodec-[\d.]+\.zip", core[0]
    ):
        yield "expected a single LibreCodec application ZIP, not symbols or dependencies"
    for repo, app in APPS.items():
        path = f"/{app['slug']}/"
        if repo not in tools or tools[repo].path != path or path not in pages:
            yield f"{repo}: missing catalog entry or guide {path}"
            continue
        guide = pages[path]
        if guide.language != tools[repo].language:
            yield f"{repo}: the guide and its card are in different languages"
        if ("files" in app) == ("branch" in app):
            yield f"{repo}: offer the files of a release or the code of a branch"
            continue
        listed = app.get("files", [])
        files = {f"{GITHUB}{repo}/releases/download/{app['tag']}/{name}": size for _, name, size in listed}
        expected = list(files) if listed else [f"{GITHUB}{repo}/archive/refs/heads/{app['branch']}.zip"]
        downloads = [link for link in guide.links if "/releases/download/" in link or "/archive/refs/" in link]
        if len(files) != len(listed) or downloads != expected or files != guide.sizes:
            yield f"{repo}: the published files do not match the reviewed list"
        if listed and GITHUB + repo + "/releases/latest" not in guide.links:
            yield f"{repo}: missing link to newer releases"
        apps = [item for text in guide.data for item in json.loads(text)["@graph"]
                if item["@type"] in ("SoftwareApplication", "WebApplication")]
        if len(apps) != 1 or apps[0].get("downloadUrl") != downloads:
            yield f"{repo}: download links disagree with the structured data"


def check_catalog_data(pages):
    """The site in Italian trusts catalog.json: it must name the same projects, addresses and files as these pages."""
    try:
        records = json.loads((SITE / "catalog.json").read_text(encoding="utf-8"))["projects"]
        listed = [(item["name"], item["repo"], item["groups"]) for item in records]
        targets = [(item["repo"], item["url"], {file["url"]: file["bytes"] for file in item["files"]}) for item in records]
    except (OSError, ValueError, KeyError, TypeError) as problem:
        yield f"invalid catalog data: {problem}"
        return
    if listed != [(tool.name, tool.repo, tool.filters.split()) for tool in TOOLS]:
        yield "catalog.json and the cards do not list the same projects"
    for repo, url, files in targets:
        path = url.removeprefix(BASE)
        if path not in pages["/"].links:
            yield f"{repo}: the address in catalog.json is not on its card"
        if files != (pages[path].sizes if path in pages else {}):
            yield f"{repo}: the files in catalog.json differ from the guide"


def check_printer_hub(pages):
    """The page of the SPARKX i7 leads to every other 3D printing project of the catalog."""
    path = "/" + sparkx_i7.PATH
    tools = {tool.repo: tool for tool in TOOLS}
    if path not in pages or destination(tools[sparkx_i7.REPO]) != path:
        yield "missing SPARKX i7 page or catalog entry"
        return
    printing = {destination(tool) for tool in TOOLS if "printing" in tool.filters.split()} - {path}
    named = {destination(tools[repo]) for _, repo in sparkx_i7.TASKS}
    if named != printing or not printing <= set(pages[path].links):
        yield f"{path}: the tasks and the 3D printing projects of the catalog differ"


def check_fingerprint(pages):
    """The page that reads the device cannot send anything, and has no other script."""
    page = pages.get("/browser-fingerprint/")
    if page is None or not {"fingerprint", "show-id", "signals", "short-id", "whole-id"}.issubset(page.ids):
        yield "missing browser fingerprint test"
    elif page.policy != format_check.POLICY or page.scripts != ["/assets/fingerprint.js"]:
        yield f"{page.address}: keep the test without connections and other scripts"


def check_guides(pages):
    """Model downloads are files at a Git revision, not application release archives."""
    guide = pages.get("/" + sparkx.PATH)
    if guide is None or guide.address not in pages["/"].links:
        yield "missing SPARKX model guide or catalog entry"
        return
    expected = {sparkx.RAW + name: size for item in sparkx.MODELS for name, size in item["files"]}
    if len(expected) != 4 or guide.models != expected or sparkx.LICENCE not in guide.links:
        yield "check the two model configurations, download sizes and licence link"
    for item in sparkx.MODELS:
        files = dict(item["files"])
        if sorted(Path(name).suffix for name in files) != [".FCStd", ".stl"]:
            yield "each model requires a FreeCAD document and an STL mesh"
        if any(size != 84 + item["triangles"] * 50 for name,size in files.items() if name.endswith(".stl")):
            yield f"{item['name']}: triangle count and binary STL size disagree"
    metadata = [piece for block in guide.data for piece in json.loads(block)["@graph"] if piece["@type"] == "3DModel"]
    encoded = {item["contentUrl"] for part in metadata for item in part["encoding"]}
    if len(metadata) != 2 or encoded != set(expected):
        yield "SPARKX 3D model metadata does not match the visible links"
    if len(guide_extras.BANDS) != 10 or len(guide_extras.PRESETS) != 10:
        yield "expected ten frequency bands and ten presets"
    for name, gains in guide_extras.PRESETS.items():
        if len(gains) != len(guide_extras.BANDS) or not all(-15 <= value <= 15 for value in gains):
            yield f"{name}: invalid number of bands or a gain outside the slider range"
    required = {"/easy-video-trimmer/": ["clip-in", "clip-out", "clip-result"],
                "/fast-system-equalizer/": ["preset", "gains", "gain-readout"], "/gbz/": ["guide-preview"]}
    drafted = {f"/{app['slug']}/" for app in APPS.values() if app.get("generated")}
    for path, ids in required.items():
        if path in drafted:
            continue  # The preview was made for the release that the guide by hand describes
        if path not in pages or not set(ids).issubset(pages[path].ids):
            yield f"{path} is missing part of its guide"


def check_drafts(pages):
    """Guides drafted from a README: readable texts, answers that are on the page, and links from other pages."""
    tools = {tool.repo: tool for tool in TOOLS}
    new = auto.new_projects(AUTO)
    for repo, app in APPS.items():
        path = f"/{app['slug']}/"
        if not app.get("generated") or path not in pages:
            continue
        page = pages[path]
        main = page.source.partition('<main id="main"')[2]
        words = re.sub(r"\s+", " ", re.sub(r"<pre.*?</pre>|<[^>]+>", " ", main, flags=re.S))
        for left in re.findall(r"\*\*|\]\(|```|!\[|&lt;/?(?:p|a|b|br|img|div)\b|\bundefined\b|\bNone\b", words):
            yield f"{path}: {left} left from the README"
        if len(words.split()) < 120:
            yield f"{path}: too little text for a page of its own"
        graph = [item for text in page.data for item in json.loads(text)["@graph"]]
        answers = [item for block in graph if block["@type"] == "FAQPage" for item in block["mainEntity"]]
        if any(item["name"] not in page.words or item["acceptedAnswer"]["text"] not in page.words for item in answers):
            yield f"{path}: a question in the structured data is not on the page"
        if not app["related"] or any(other not in tools for other in app["related"]):
            yield f"{path}: missing related projects"
        links = [other for other in pages.values() if other is not page and path in other.links]
        if repo in new and len(links) < 2:
            yield f"{path}: only {len(links)} page leads here"


def check_sound_guides(pages):
    """Distinguish the two Dolby labels and point to a real diagnostic, in every language."""
    homes = pages["/librecodec/"].alternates
    guides = pages["/librecodec/no-sound-dts-dolby/"].alternates
    for code in LANGUAGES:
        if not homes.get(code) or not guides.get(code):
            yield f"{code}: missing audio guide or download page"
            continue
        path = guides[code].removeprefix(BASE)
        page = pages.get(path)
        home = pages.get(homes[code].removeprefix(BASE))
        if not page or not home or path + "#ac3" not in home.links:
            yield f"{code}: missing link to the AC-3 explanation"
            continue
        for name, field in [("title", page.title), ("description", page.meta.get("description", ""))]:
            if not all(term in field for term in ("AC-3", "E-AC-3", "DTS", "Windows 11")):
                yield f"{path}: missing audio format or system in {name}"
        for term in ("24H2", "Dolby Digital (AC-3)", "Dolby Digital Plus (E-AC-3)", "lcctl.exe status", "lcctl.exe probe"):
            if term not in page.words:
                yield f"{path}: no visible information about {term}"
        if not any(link.startswith("https://support.microsoft.com/") for link in page.links):
            yield f"{path}: missing Windows support reference"


def check_release_data(pages):
    """All download pages must work and agree even if JavaScript and GitHub are unavailable."""
    try:
        record = validated(json.loads((SITE / "librecodec/release.json").read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError) as problem:
        yield f"invalid LibreCodec manifest: {problem}"
        return
    expected = {
        "softwareVersion": record["version"], "datePublished": record["date"],
        "downloadUrl": record["url"], "fileSize": megabytes(record["size"]) + " MB",
    }
    homes = set(pages["/librecodec/"].alternates.values())
    for path, page in pages.items():
        has_download = path == "/" or (path.startswith("/librecodec/") and "local-file" not in page.ids)
        if not has_download:
            if "/assets/release.js" in page.scripts:
                yield f"{path}: unnecessary version request"
            continue
        if page.scripts.count("/assets/release.js") != 1 or page.sizes != {record["url"]: record["size"]}:
            yield f"{path}: missing release lookup or incorrect ZIP and byte count"
        size = megabytes(record["size"], page.language[:2])
        if (f'<span data-release-size>{size}</span>' not in page.source or
                f'data-download="{record["version"]}"' not in page.source or record["version"] not in page.words):
            yield f"{path}: version or visible file size differs from manifest"
        if page.canonical in homes:
            apps = [item for data in page.data for item in json.loads(data)["@graph"]
                    if item["@type"] == "SoftwareApplication" and item.get("name") == "LibreCodec"]
            if len(apps) != 1 or any(apps[0].get(key) != value for key, value in expected.items()):
                yield f"{path}: LibreCodec structured data differ from the release"


def check_picture_and_video_guides(pages):
    """JPEG XL and AV1: name the free alternatives of Microsoft and what they need, in every language."""
    topics = {
        "/librecodec/jxl-windows-11/": (
            ("JXL", "JPEG XL", "Windows 11"), (".jxl", "Windows 10"),
            ("24H2", "23H2", "winver", "Chrome 155", "Firefox 158", "Edge"), "https://apps.microsoft.com/detail/9mzprth5c0tb"),
        "/librecodec/av1-windows-11/": (
            ("AV1", "Windows 11"), ("AV1", "VLC"),
            ("GPU DECODING", "lcctl.exe status", "GeForce RTX 30", "RX 6500 XT", "MediaInfo"), "https://apps.microsoft.com/detail/9mvzqvxjbq9v"),
    }
    for start, (title, description, words, extension) in topics.items():
        family = pages[start].alternates if start in pages else {}
        for code in LANGUAGES:
            page = pages.get(family.get(code, "").removeprefix(BASE))
            if page is None:
                yield f"{start}: missing in {code}"
                continue
            for name, field, terms in (("title", page.title, title), ("description", page.meta.get("description", ""), description),
                                       ("text", page.words, words)):
                missing = [term for term in terms if term not in field.replace("\u00a0", " ")]
                if missing:
                    yield f"{page.address}: {', '.join(missing)} not in the {name}"
            if extension not in page.links:
                yield f"{page.address}: missing link to the extension of Microsoft"


def check_translations(pages):
    """A language switch must keep the topic, not just link to a page in the right language."""
    records = {code: import_module(f"content.librecodec_{code}") for code in LANGUAGES}
    available = "file-guides" in pages["/librecodec/"].ids
    if ("/librecodec/#file-guides" in pages["/"].links) != available:
        yield "the catalog link to the file guides must follow their release gate"
    groups = {}
    for code, module in records.items():
        lang = module.LANGUAGE
        home = "/librecodec/" if code == "en" else f"/librecodec/{code}/"
        paths = dict(lang["slugs"])
        if available:
            paths.update({key: item["slug"] for key, item in module.WORKSHOP["articles"].items()})
        for key, slug in paths.items():
            path = home + (slug + "/" if slug else "")
            groups.setdefault(key, {})[code] = BASE + path
            page = pages.get(path)
            if not page or page.language != lang["html"] or page.meta.get("og:locale") != lang["og"]:
                yield f"{path}: missing translation or incorrect locale"
                continue
            # The French typography pass uses non-breaking spaces in visible text, not in attributes.
            share_title = page.meta.get("og:title", "").replace("\u00a0", " ")
            if page.meta.get("og:url") != page.canonical or share_title != page.title.replace("\u00a0", " "):
                yield f"{path}: inconsistent sharing metadata"
            if "max-image-preview:large" not in page.meta.get("robots", ""):
                yield f"{path}: check image preview permissions"
            if key not in ("home", "check"):
                expected_image = f"{BASE}/assets/og/guide-{key}.png"
                articles = [item for data in page.data for item in json.loads(data)["@graph"] if item["@type"] == "TechArticle"]
                if (page.meta.get("og:type") != "article" or page.meta.get("og:image") != expected_image or
                        len(articles) != 1 or articles[0].get("image") != expected_image):
                    yield f"{path}: article and sharing image must match the guide topic"
    for key, links in groups.items():
        expected = {**links, "x-default": links["en"]}
        for address in links.values():
            page = pages.get(address.removeprefix(BASE))
            if page is None or page.alternates != expected:
                yield f"{address}: language switch must point to the same {key} topic"
    if sum(path.startswith("/librecodec/") for path in pages) != len(LANGUAGES) * len(groups):
        yield "unexpected number of translated pages"


def check_handbook(pages):
    """A complete family or no family, according to the static release on the download page."""
    home = pages["/librecodec/"]
    versions = [item.get("softwareVersion") for text in home.data for item in json.loads(text)["@graph"]
                if item.get("@type") == "SoftwareApplication" and item.get("name") == "LibreCodec"]
    if len(versions) != 1:
        yield "cannot determine the LibreCodec version"
        return
    enabled = handbook.enabled({"version": versions[0]})
    expected = set()
    for code in LANGUAGES:
        folder = home.alternates[code].removeprefix(BASE)
        start = pages[folder]
        articles = import_module(f"content.librecodec_{code}").WORKSHOP["articles"]
        if articles.keys() != handbook.RELATED.keys():
            yield f"{code}: incomplete guide texts"
        if ("file-guides" in start.ids) != enabled:
            yield f"{folder}: guide index and release do not match"
        for key, item in articles.items():
            path = folder + item["slug"] + "/"
            if not enabled:
                if path in pages or path in start.links:
                    yield f"guide visible before stable release: {path}"
                continue
            expected.add(path)
            article = pages.get(path)
            if not article or start.links.count(path) != 1:
                yield f"{path}: expected one direct guide link"
                continue
            if folder + "#install" not in article.links or folder + "#file-guides" not in article.links:
                yield f"{path}: missing local instructions or guide index"
            if REPO + "/releases/tag/v0.16.0" not in article.links or "0.16.0" not in article.words:
                yield f"{path}: missing version or reference"
            pictures = [img for img in article.images if img["src"].startswith("/assets/examples/")]
            if len(pictures) != len(handbook.MEDIA.get(key, ())) or any(not img.get("alt") or not img.get("height") for img in pictures):
                yield f"{path}: missing example or image description"
            if key == "office" and "samples.xlsx" not in article.words:
                yield f"{path}: missing workbook example"
            if key == "av2" and "av2-main10.mp4" not in article.words:
                yield f"{path}: missing video example"
    actual = {p.address for p in pages.values() if "file-example" in p.ids}
    if actual != expected or len(actual) != (len(LANGUAGES) * len(handbook.RELATED) if enabled else 0):
        yield "incomplete set of file guides"
    if (SITE / "assets/examples").exists() != enabled:
        yield "examples and release do not match"
    for key in handbook.RELATED:
        if (SITE / "assets/og" / f"guide-{key}.png").exists() != enabled:
            yield f"{key}: sharing picture and release do not match"


def check_font_weights(pages):
    """Keep the four type weights tested in Edge on Windows."""
    sources = {f"/assets/{path.name}": path.read_text(encoding="utf-8") for path in sorted((SITE / "assets").glob("*.css"))}
    sources.update({address: page.source for address, page in pages.items()})
    for address, source in sources.items():
        values = re.findall(r"font-weight\s*:\s*([\w-]+)", source) + re.findall(r"\bfont\s*:\s*(\d{3})\b", source)
        for value in sorted(set(values) - WEIGHTS):
            yield f"{address}: font weight {value}; use 400, 600, 700 or 800"


def check_format_tools(pages):
    """Every language has one local checker, reachable from its product page and all its guides."""
    checkers = {page.language[:2]: page for page in pages.values() if "local-file" in page.ids}
    if set(checkers) != set(LANGUAGES) or sum("local-file" in p.ids for p in pages.values()) != len(LANGUAGES):
        yield "missing or duplicated format checker language"
        return
    expected = {code: BASE + page.address for code, page in checkers.items()}
    expected["x-default"] = expected["en"]
    if checkers["en"].address not in pages["/"].links:
        yield "missing link from the project catalog to the file checker"
    for code, tool in checkers.items():
        if tool.alternates != expected:
            yield f"{tool.address}: check the language links"
        if not {"finding", "examples", "fallback", "file-privacy", "drop-area"}.issubset(tool.ids):
            yield f"{tool.address}: missing checker controls or explanation"
        if tool.policy != format_check.POLICY or "connect-src 'none'" not in tool.policy or "form-action 'none'" not in tool.policy:
            yield f"{tool.address}: missing restrictions on connections or form submission"
        if tool.scripts != ["/assets/format-check.js", "/assets/embed.js"] or re.search(r"<form\b|data-download", tool.source):
            yield f"{tool.address}: keep the file checker separate from forms and downloads"
        buttons = re.findall(r'data-example="([A-Z0-9]+)" aria-pressed="(true|false)"', tool.source)
        if buttons != [(key, "true" if key == "HEIC" else "false") for key in ("HEIC", "JPEG", "JXL", "MOV", "MP4", "AV1")]:
            yield f"{tool.address}: incomplete example selector or wrong initial selection"
        advice = import_module(f"content.librecodec_{code}").CHECK["advice"]
        if not all(key in advice.get("av1", "") for key in ("av01", "avc1", "AV1", "H.264")):
            yield f"{tool.address}: distinguish video codec tags av01 and avc1"
        if not all(key in advice.get("jxl", "") for key in ("JPEG XL", ".jxl", ".jpg")):
            yield f"{tool.address}: missing JPEG XL explanation"
        apps = [item for text in tool.data for item in json.loads(text)["@graph"] if item["@type"] == "WebApplication"]
        if len(apps) != 1 or apps[0].get("url") != tool.canonical or apps[0].get("inLanguage") != tool.language:
            yield f"{tool.address}: application description does not match page"
        related = [p for path, p in pages.items() if path.startswith("/librecodec/") and p != tool
                   and p.language[:2] == code and "file-example" not in p.ids]
        if len(related) != len(ALL_GUIDES) + 1 or any(tool.address not in p.links or p.address not in tool.links for p in related):
            yield f"{tool.address}: missing a link from or to the product or a guide"


def check_embeds(pages):
    """Other sites open these tools in a frame, at #embed. The other pages do not need its files."""
    for path, page in pages.items():
        tool = "local-file" in page.ids or "calculator" in page.ids
        parts = {"embed" in page.ids, "/assets/embed.css" in page.files, "/assets/embed.js" in page.scripts}
        if parts != {tool}:
            yield f"{path}: {'incomplete' if tool else 'unnecessary'} version for a frame"


def check_model_files():
    """Check one Git tree without fetching any FreeCAD document or mesh."""
    url = f"https://api.github.com/repos/tiadiff/{sparkx.REPO}/git/trees/{sparkx.REVISION}?recursive=1"
    request = urllib.request.Request(url, headers={"User-Agent": "tiadiff.github.io model check"})
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            tree = json.load(response)
        sizes = {item["path"]: item["size"] for item in tree["tree"] if item["type"] == "blob"}
        if tree["truncated"] or "LICENSE" not in sizes:
            yield "incomplete SPARKX reference tree"
        for model in sparkx.MODELS:
            for path, size in model["files"]:
                if sizes.get(path) != size:
                    yield f"review model path and byte count: {path}"
    except (OSError, KeyError, ValueError) as problem:
        yield f"could not check model files: {problem}"


def check_downloads(pages):
    """Read release metadata, never the archives themselves. One API call per release."""
    by_tag = {}
    for page in pages.values():
        for url, size in page.sizes.items():
            match = re.fullmatch(re.escape(GITHUB) + r"([\w.-]+)/releases/download/([\w.-]+)/[\w.-]+", url)
            if not match or size <= 0:
                yield f"unexpected archive link or size: {url}"
                continue
            by_tag.setdefault(match.groups(), {})[url] = size
    for (repo, tag), expected in by_tag.items():
        api = f"https://api.github.com/repos/tiadiff/{repo}/releases/tags/{tag}"
        request = urllib.request.Request(api, headers={"User-Agent": "tiadiff.github.io release check"})
        try:
            with urllib.request.urlopen(request, timeout=15) as response:
                release = json.load(response)
            assets = {file["browser_download_url"]: file["size"] for file in release["assets"] if file["state"] == "uploaded"}
            for url, size in expected.items():
                if release["draft"] or release["prerelease"] or assets.get(url) != size:
                    yield f"review the release URL and size: {url}"
        except (OSError, ValueError, KeyError) as problem:
            yield f"could not check {repo} / {tag}: {problem}"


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


def check_robots(robots):
    """Require one live sitemap declaration; duplicates and retired maps are errors."""
    expected = f"{BASE}/sitemap.xml"
    declarations = re.findall(r"^[ \t]*sitemap[ \t]*:[ \t]*([^#\r\n]*)", robots, re.I | re.M)
    listed = Counter(value.strip() for value in declarations)
    if not listed[expected]:
        yield f"missing sitemap in robots.txt: {expected}"
    for url, count in listed.items():
        if url != expected:
            yield f"unexpected sitemap in robots.txt: {url}"
        if count > 1:
            yield f"duplicate sitemap in robots.txt: {url}"


def main():
    pages = {page.address: page for page in (Page(path) for path in sorted(SITE.rglob("index.html")))}
    problems = [f"{address}: {problem}" for address, page in pages.items() for problem in check(page, pages)]

    for name, values in (("title", [page.title for page in pages.values()]), ("description", [page.meta.get("description") for page in pages.values()])):
        problems += [f"the {name} is used more than once: {value}" for value, times in Counter(values).items() if times > 1]
    robots = (SITE / "robots.txt").read_text(encoding="utf-8")
    problems += list(check_robots(robots))
    for href in Page(SITE / "404.html").links:
        if href.startswith("/") and not exists(href.partition("#")[0]):
            problems.append(f"404 page: broken local link {href}")

    problems += list(check_search_routes(pages))
    problems += list(check_catalog(pages))
    problems += list(check_catalog_data(pages))
    problems += list(check_guides(pages))
    problems += list(check_drafts(pages))
    problems += list(check_printer_hub(pages))
    problems += list(check_fingerprint(pages))
    problems += list(check_format_tools(pages))
    problems += list(check_embeds(pages))
    problems += list(check_font_weights(pages))
    problems += list(check_sound_guides(pages))
    problems += list(check_picture_and_video_guides(pages))
    problems += list(check_handbook(pages))
    problems += list(check_release_data(pages))
    problems += list(check_translations(pages))
    if "--downloads" in sys.argv or "--links" in sys.argv:
        problems += list(check_downloads(pages))
        problems += list(check_model_files())
    if "--links" in sys.argv:
        outside = sorted({BASE + path for path in STANDALONE_PAGES.values()} | {
            link.partition("#")[0] for page in pages.values() for link in page.links
            if link.startswith("http") and "/releases/download/" not in link and not link.startswith(sparkx.RAW)
        })
        with ThreadPoolExecutor(8) as workers:
            problems += [f"{address}: {problem}" for address, problem in zip(outside, workers.map(open_address, outside)) if problem]

    print("\n".join(problems) or f"{len(pages)} pages, no mistakes")
    sys.exit(bool(problems))


if __name__ == "__main__":
    main()
