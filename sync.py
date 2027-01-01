"""Brings the catalog in line with the public repositories on GitHub: new projects, new releases and their pictures.

    python sync.py                 writes what has changed in content/auto and in assets
    python sync.py --dry-run       only says what would change
    python sync.py --exclude a,b   leaves out some repositories
    python sync.py --audit         after build.py: what search engines find on the pages drafted here
    python sync.py --finish        after publishing: homepage, topics and description of the new repositories, where empty

Every command can also write its result as JSON with --report FILE. The token of GitHub is read from GITHUB_TOKEN.
Pictures need Pillow, and the cover for social networks needs Chrome or Edge. Nothing is published from here:
build.py and check.py come next, and then a commit.
"""

import argparse
import base64
import hashlib
import io
import json
import os
import re
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path
from urllib.parse import quote, urljoin, urlsplit

from build import BASE, ROOT
from content import auto, draft, guide_extras, sparkx, sparkx_i7
from content.home import BY_HAND, FILTERS, NO_CARD
from content.icons import PATHS

OWNER = "tiadiff"
API = "https://api.github.com"
AGENT = "tiadiff.github.io catalog"
LEAVE_OUT, LET_IN = "no-site", "on-site"  # Topics of a repository on GitHub: to keep it out, or to let a fork in
RESERVED = {"assets", "librecodec", "calcolo-tasse-rider", sparkx.PATH.strip("/"), sparkx_i7.PATH.strip("/")}
PICTURES = ("image", "dimensions", "alt", "caption", "cover")


# ---------------------------------------------------------------------------------------------------------------------
# GitHub


def ask(path, *, body=None, method=None):
    """An answer of the API, or None if there is nothing at that address or GitHub has blocked it."""
    headers = {"Accept": "application/vnd.github+json", "User-Agent": AGENT, "X-GitHub-Api-Version": "2022-11-28"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    data = json.dumps(body).encode() if body is not None else None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(API + path, data, headers, method=method), timeout=30) as answer:
                text = answer.read()
                return json.loads(text) if text else {}
        except urllib.error.HTTPError as problem:
            if problem.code in (404, 451):
                return None
            if problem.code < 500 or attempt == 2:
                raise
        except (urllib.error.URLError, TimeoutError):
            if attempt == 2:
                raise
        time.sleep(3 * (attempt + 1))


def fetch(url, limit=15_000_000):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": AGENT}), timeout=40) as answer:
        data = answer.read(limit + 1)
        if len(data) > limit:
            raise ValueError("the file is too large")
        return answer.url, data


def repositories():
    found, page = [], 1
    while True:
        batch = ask(f"/users/{OWNER}/repos?type=owner&per_page=100&sort=full_name&page={page}")
        found += batch or []
        if len(batch or []) < 100:
            break
        page += 1
    if not found:
        raise RuntimeError("GitHub lists no repository: nothing has been changed")
    return {repo["name"]: repo for repo in found}


def latest(repo):
    """The release that GitHub shows as the latest. Drafts and prereleases are never the latest."""
    release = ask(f"/repos/{OWNER}/{repo}/releases/latest")
    return release if release and not release["draft"] and not release["prerelease"] else None


def readme_of(repo):
    answer = ask(f"/repos/{OWNER}/{repo}/readme")
    return (answer["path"], base64.b64decode(answer["content"]).decode("utf-8", "replace")) if answer else ("", "")


def own_page(project):
    """The page that a repository publishes by itself on this domain, when search engines can show it."""
    path = f"/{project['name']}/"
    if not project["has_pages"]:
        return ""
    try:
        url, data = fetch(BASE + path, 2_000_000)
    except (urllib.error.URLError, TimeoutError, ValueError):
        return ""
    page = data.decode("utf-8", "replace")
    canonical = re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', page)
    hidden = re.search(r'<meta[^>]+name="robots"[^>]+noindex|http-equiv="refresh"', page, re.I)
    return path if url == BASE + path and not hidden and (not canonical or canonical.group(1) == url) else ""


# ---------------------------------------------------------------------------------------------------------------------
# What the catalog should have


def wanted(project, excluded):
    """Own, public and alive. A fork belongs to somebody else, unless its topics say that it is here on purpose."""
    return not (project["private"] or (project["fork"] and LET_IN not in project["topics"]) or project["archived"] or project["disabled"]
                or project.get("is_template") or LEAVE_OUT in project["topics"]
                or project["name"] in NO_CARD or project["name"].lower() in excluded)


def approve(entry, used):
    """Stops a page that check.py would refuse, so that one repository cannot hold back the others."""
    tool, guide = entry["tool"], entry.get("guide")
    if tool["icon"] not in PATHS or not set(tool["filters"].split()) <= {key for key, _ in FILTERS} - {"all"}:
        raise ValueError("no icon or category for this project")
    if guide:
        if not 20 <= len(guide["title"]) <= 70 or not 80 <= len(guide["description"]) <= 165:
            raise ValueError("no good title or description: write a longer description on GitHub")
        if not guide.get("related"):
            raise ValueError("no similar project in the catalog")
        for value in (guide["title"], guide["description"], guide["slug"]):
            if value in used:
                raise ValueError(f"already used by another page: {value}")
            used.add(value)


def address(tool, guide, repo, taken):
    """A free address on the site, from the name of the program or from the one of the repository."""
    for slug in (draft.slugify(tool["name"]), draft.slugify(repo), draft.slugify(repo) + "-app"):
        if slug and slug not in taken:
            guide["slug"], tool["path"] = slug, f"/{slug}/"
            return
    raise ValueError("no free address for the page")


def plan(projects, excluded=()):
    """The entries that content/auto should have, and the repositories to look at with the reason."""
    saved, entries, waiting, doubts = auto.saved(), {}, {}, {}
    known = {repo: (projects[repo]["topics"], tool.filters) for repo, tool in BY_HAND.items() if repo in projects}
    used = {value for guide in auto.BY_HAND.values() for value in (guide["title"], guide["description"], guide["slug"])}
    taken = RESERVED | {guide["slug"] for guide in auto.BY_HAND.values()} | {name.lower() for name, item in projects.items() if item["has_pages"]}

    for repo in BY_HAND:
        if repo not in projects or projects[repo]["private"] or projects[repo]["archived"]:
            waiting[repo] = "it is in the catalog, but it is no longer a public project"
    for repo, guide in auto.BY_HAND.items():
        special = guide["slug"] in guide_extras.SCRIPTS and guide["slug"] in guide_extras.POLICIES
        if repo in waiting or (release := None if special else latest(repo)) is None or release["tag_name"] == guide.get("tag"):
            continue
        tool = BY_HAND[repo]
        if repo.lower() in excluded:
            continue
        if "tag" in guide:
            reviewed = ask(f"/repos/{OWNER}/{repo}/releases/tags/{quote(guide['tag'])}")
            if reviewed and reviewed["published_at"] >= release["published_at"]:
                continue
            files = draft.same_line(guide["tag"], release["tag_name"]) and draft.same_files(guide["files"], release, tool.filters, tool.language)
            if files:
                entries[repo] = {"release": {"tag": release["tag_name"], "files": files}, "over": auto.described(guide)}
                continue
        elif not draft.files_of(release, tool.filters, tool.language):
            continue
        try:
            path, source = readme_of(repo)
            others = {other: value for other, value in known.items() if other != repo}
            entry = draft.draft(projects[repo], source, release, others, base=(tool._asdict(), guide))
            approve(entry, used - {guide["title"], guide["description"], guide["slug"]})
            entries[repo] = {**entry, "over": auto.described(guide), "readme": path}
        except ValueError as problem:
            waiting[repo] = f"{release['tag_name']} is out, but {problem}"

    for repo, project in projects.items():
        if repo in BY_HAND or not wanted(project, excluded):
            continue
        try:
            path, source = readme_of(repo)
            project = {**project, "topics": [topic for topic in project["topics"] if topic not in (LEAVE_OUT, LET_IN)]}
            project["topics"] = draft.suggest(project, source, known)
            page = own_page(project)
            entry = draft.draft(project, source, latest(repo), known, page=page)
            if "guide" in entry:
                address(entry["tool"], entry["guide"], repo, taken)
                taken.add(entry["guide"]["slug"])
            approve(entry, used)
            entries[repo] = {**entry, "added": saved.get(repo, {}).get("added", date.today().isoformat()), "readme": path}
        except ValueError as problem:
            waiting[repo] = str(problem)
            if repo in saved and "over" not in saved[repo]:
                entries[repo] = saved[repo]  # It was good yesterday: keep it
    for repo, entry in entries.items():
        if entry.get("doubts"):
            doubts[repo] = entry["doubts"]
    return entries, waiting, doubts


# ---------------------------------------------------------------------------------------------------------------------
# Pictures


def digest(*parts):
    return hashlib.sha1("\0".join(map(str, parts)).encode()).hexdigest()[:16]


def original(project, readme, place):
    """The address of a picture of a README, only if it is on GitHub."""
    base = f"https://raw.githubusercontent.com/{OWNER}/{project['name']}/{quote(project['default_branch'])}/"
    folder = "" if place.startswith("/") else readme.rpartition("/")[0]
    url = urljoin(f"{base}{folder}/" if folder else base, place.lstrip("/"))
    url = re.sub(r"^https://github\.com/([^/]+/[^/]+)/(?:blob|raw)/", r"https://raw.githubusercontent.com/\1/", url).removesuffix("?raw=true")
    host = urlsplit(url).hostname or ""
    return url if url.startswith("https://") and (host == "github.com" or host.endswith(".githubusercontent.com")) else ""


def take_picture(project, entry, before, stem):
    """The first good picture of the README, as WebP. Returns its digest and its file, if there is one."""
    from PIL import Image, UnidentifiedImageError

    guide = entry["guide"]
    target = ROOT / f"assets/apps/{stem}.webp"
    for alt, place in guide.get("pictures", [])[:6]:
        url = original(project, entry["readme"], place)
        if not url:
            continue
        try:
            data = fetch(url)[1]
            mark = hashlib.sha1(data).hexdigest()[:16]
            words = {"alt": draft.fit(alt, 220) if len(alt) > 12 else f"{entry['tool']['name']}: {guide['subtitle']}"}
            words["caption"] = draft.full_stop(draft.fit(draft.sentences(words["alt"])[0], 130))
            if before.get("made", {}).get("picture") == mark and before["guide"].get("image") == f"apps/{stem}.webp" and target.exists():
                guide.update(image=f"apps/{stem}.webp", dimensions=before["guide"]["dimensions"], **words)
                return mark, target
            with Image.open(io.BytesIO(data)) as image:
                image.seek(0)
                if image.width < 320 or image.height < 120 or not .25 < image.width / image.height < 5:
                    continue
                still = image.convert("RGBA" if "A" in image.getbands() or "transparency" in image.info else "RGB")
            still.thumbnail((1160, 900), Image.Resampling.LANCZOS)
            still.save(target, "WEBP", quality=82, method=6)
            guide.update(image=f"apps/{stem}.webp", dimensions=list(still.size), **words)
            return mark, target
        except (urllib.error.URLError, TimeoutError, ValueError, UnidentifiedImageError, OSError):
            continue
    return "", None


def take_cover(project, entry, before, stem, picture, mark):
    """The picture for links, 1280 by 640: the social preview uploaded on GitHub, or one made from the name and the screenshot."""
    import pictures
    from PIL import Image

    guide, target = entry["guide"], ROOT / f"assets/og/{stem}.png"
    uploaded = ""
    if "over" not in entry and os.environ.get("GITHUB_TOKEN"):
        query = f'query {{ repository(owner: "{OWNER}", name: "{project["name"]}") {{ usesCustomOpenGraphImage openGraphImageUrl }} }}'
        answer = ask("/graphql", body={"query": query}) or {}
        found = (answer.get("data") or {}).get("repository") or {}
        uploaded = found.get("openGraphImageUrl", "") if found.get("usesCustomOpenGraphImage") else ""
    made = digest(uploaded) if uploaded else digest(entry["tool"]["name"], guide["subtitle"], entry["tool"]["platform"], mark, pictures.PROJECT)
    guide["cover"] = f"{stem}.png"
    if before.get("made", {}).get("cover") == made and target.exists():
        return made
    if uploaded:
        try:
            with Image.open(io.BytesIO(fetch(uploaded)[1])) as image:
                wide = image.convert("RGB")
            scale = max(1280 / wide.width, 640 / wide.height)
            wide = wide.resize((round(wide.width * scale), round(wide.height * scale)), Image.Resampling.LANCZOS)
            left, top = (wide.width - 1280) // 2, (wide.height - 640) // 2
            wide.crop((left, top, left + 1280, top + 640)).quantize(colors=256).save(target, optimize=True)
            return made
        except (urllib.error.URLError, TimeoutError, ValueError, OSError):
            pass
    browser = pictures.find_browser()
    if not browser:
        guide["cover"] = "home.png"
        return ""
    try:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
            pictures.take(stem, *pictures.project(entry["tool"], guide, picture), browser, folder)
    except (subprocess.SubprocessError, OSError):
        target.unlink(missing_ok=True)  # The browser is being updated, for example: the next run tries again
        guide["cover"] = "home.png"
        return ""
    return made


def illustrate(project, entry, before):
    """Pictures of a guide. The ones of a guide written by hand stay as they are, for when it will be brought up to date."""
    guide = entry["guide"]
    stem = guide["slug"] + (f"-{draft.slugify(guide.get('tag', 'new'))}" if "over" in entry else "")
    mark, picture = take_picture(project, entry, before, stem)
    cover = take_cover(project, entry, before, stem, picture, mark)
    if not picture:
        guide.update(image=f"og/{guide['cover']}", dimensions=[1280, 640],
                     alt=f"{entry['tool']['name']}: {guide['subtitle']}", caption=draft.full_stop(guide["subtitle"]))
    entry["made"] = {"picture": mark, "cover": cover}


def files_of(entry):
    guide = entry.get("guide", {})
    found = {f"assets/{guide['image']}"} if "image" in guide else set()
    return found | ({f"assets/og/{guide['cover']}"} if "cover" in guide else set())


# ---------------------------------------------------------------------------------------------------------------------
# Commands


def texts(entry):
    """What a reader sees, without the pictures: enough to know whether something has changed."""
    guide = {key: value for key, value in entry.get("guide", {}).items() if key not in (*PICTURES, "pictures")}
    return json.loads(json.dumps({**{key: entry.get(key) for key in ("tool", "release", "over")}, "guide": guide}))


def summary(repo, entry):
    tool, guide = entry.get("tool") or BY_HAND[repo]._asdict(), entry.get("guide", {})
    return {"repo": repo, "name": tool["name"], "url": BASE + tool["path"], "version": (guide or entry.get("release", {})).get("tag", ""),
            "title": guide.get("title", ""), "description": guide.get("description", ""), "own_page": "over" not in entry and not guide}


def synchronise(excluded, dry_run):
    projects = repositories()
    entries, waiting, doubts = plan(projects, excluded)
    saved = auto.saved()
    result = {key: [] for key in ("added", "rewritten", "released", "refreshed", "removed")}
    for repo, entry in entries.items():
        before = saved.get(repo, {})
        if entry is before:
            continue
        changed = texts(entry) != texts(before)
        if changed:
            kind = ("released" if "release" in entry else "rewritten" if "over" in entry else "added") \
                if not before or before.get("over") != entry.get("over") or texts(before)["release"] != texts(entry)["release"] else "refreshed"
            result[kind].append(summary(repo, entry))
        if dry_run:
            continue
        if "guide" in entry:
            illustrate(projects[repo], entry, before)
        record = {key: entry[key] for key in ("tool", "guide", "release", "over", "added", "made") if key in entry}
        if "guide" in record:
            record["guide"] = {key: value for key, value in record["guide"].items() if key != "pictures"}
        if "keep" in before:
            record["keep"] = before["keep"]
        text = json.dumps(record, ensure_ascii=False, indent=1) + "\n"
        target = auto.FOLDER / f"{repo}.json"
        if not target.exists() or target.read_text(encoding="utf-8") != text:
            if not changed:
                result["refreshed"].append(summary(repo, entry))
            target.write_text(text, encoding="utf-8", newline="\n")
        entries[repo] = record
    for repo in saved.keys() - entries.keys():
        result["removed"].append({"repo": repo, "name": (saved[repo].get("tool") or {"name": repo})["name"]})
        if not dry_run:
            (auto.FOLDER / f"{repo}.json").unlink()
    if not dry_run:
        kept = {name for entry in entries.values() for name in files_of(entry)} | {"assets/og/home.png"}
        for name in {name for entry in saved.values() for name in files_of(entry)} - kept:
            (ROOT / name).unlink(missing_ok=True)
    return {**result, "waiting": waiting, "doubts": doubts}


def audit():
    """What a search engine finds on each page drafted here. Run it after build.py."""
    from check import SITE, Page

    pages = {page.address: page for page in (Page(path) for path in sorted(SITE.rglob("index.html")))}
    sitemap = (SITE / "sitemap.xml").read_text(encoding="utf-8")
    found = []
    for repo, entry in auto.read(BY_HAND).items():
        guide = entry.get("guide")
        if not guide:
            continue
        path = f"/{guide['slug']}/"
        page = pages[path]
        graph = [item for text in page.data for item in json.loads(text)["@graph"]]
        main = re.sub(r"<[^>]+>", " ", page.source.partition('<main id="main"')[2])
        found.append({
            "repo": repo, "url": BASE + path, "title": len(page.title), "description": len(page.meta["description"]), "words": len(main.split()),
            "data": [item["@type"] for item in graph], "questions": sum(len(item["mainEntity"]) for item in graph if item["@type"] == "FAQPage"),
            "links_in": sum(path in other.links for other in pages.values() if other is not page), "sitemap": f"<loc>{BASE + path}</loc>" in sitemap,
            "picture": page.meta["og:image"],
        })
    return {"pages": found}


def finish():
    """Completes the new repositories on GitHub, where somebody has left a field empty. It never replaces anything."""
    projects, done, known = repositories(), [], {}
    known = {repo: (projects[repo]["topics"], tool.filters) for repo, tool in BY_HAND.items() if repo in projects}
    for repo, entry in auto.new_projects(auto.read(BY_HAND)).items():
        project = projects.get(repo)
        if not project:
            continue
        page, fields = BASE + entry["tool"]["path"], {}
        if not project["homepage"]:
            try:
                if fetch(page, 5_000_000)[0] == page:
                    fields["homepage"] = page
            except (urllib.error.URLError, TimeoutError, ValueError):
                pass  # Not published yet: the next time
        if not project["description"]:
            fields["description"] = entry.get("guide", {}).get("description") or entry["tool"]["summary"]
        if fields:
            ask(f"/repos/{OWNER}/{repo}", body=fields, method="PATCH")
        topics = draft.suggest(project, readme_of(repo)[1], known)
        if len(topics) > len(project["topics"]):
            ask(f"/repos/{OWNER}/{repo}/topics", body={"names": topics}, method="PUT")
            fields["topics"] = topics
        if fields:
            done.append({"repo": repo, **fields})
    return {"completed": done}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--exclude", default="", help="names of repositories, separated by commas")
    parser.add_argument("--report", type=Path)
    step = parser.add_mutually_exclusive_group()
    step.add_argument("--audit", action="store_true")
    step.add_argument("--finish", action="store_true")
    options = parser.parse_args()
    excluded = {name.strip().lower() for name in options.exclude.split(",") if name.strip()}
    result = audit() if options.audit else finish() if options.finish else synchronise(excluded, options.dry_run)
    text = json.dumps(result, ensure_ascii=False, indent=1)
    if options.report:
        options.report.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
