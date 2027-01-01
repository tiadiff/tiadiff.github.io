"""Makes the site. Python 3.11 or later is enough: no other package is needed.

    python build.py                  writes the pages in _site
    python build.py --output FOLDER  writes them there
    python build.py --offline        does not ask GitHub for the latest version of LibreCodec

The texts are in content, one file for each language. Styles, scripts and pictures are in assets.
"""

import argparse
import html
import json
import re
import shutil
import subprocess
from datetime import date
from importlib import import_module
from pathlib import Path
from urllib.parse import urljoin

from content import home as catalog
from content import auto, format_check, guide_extras, handbook, sparkx, sparkx_i7
from content.releases import REPO, find_release, megabytes
from content.guides import APPS, SOURCES, WORDS
from content.icons import icon

ROOT = Path(__file__).resolve().parent
BASE = "https://tiadiff.github.io"
SITE_ID = BASE + "/#website"
COMMAND = "irm https://raw.githubusercontent.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/main/install.ps1 | iex"
LANGUAGES = ["en", "it", "de", "es", "fr", "pt", "ja", "pl", "ko", "nl"]
GUIDES = ["hevc", "heic", "sound"]  # In the menu at the top of every page
ALL_GUIDES = [*GUIDES, "jxl", "av1"]
CHECKED = date(2026, 12, 30)  # When the guides of LibreCodec were last compared with their sources
CHECKED_LATER = {"sound": date(2026, 12, 31), "jxl": date(2026, 12, 31), "av1": date(2026, 12, 31)}
HANDBOOK_CHECKED = date(2026, 12, 31)
AUTHOR = {"@type": "Person", "name": "tiadiff", "url": "https://github.com/tiadiff"}

MONTHS = {
    "en": "January February March April May June July August September October November December",
    "it": "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre",
    "de": "Januar Februar März April Mai Juni Juli August September Oktober November Dezember",
    "es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre",
    "fr": "janvier février mars avril mai juin juillet août septembre octobre novembre décembre",
    "pt": "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro",
    "pl": "stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia",
    "nl": "januari februari maart april mei juni juli augustus september oktober november december",
}

PAGES = []  # What goes in the sitemap


def long_date(day, language):
    """A date as it is written in a language."""
    if language == "ja":
        return f"{day.year}年{day.month}月{day.day}日"
    if language == "ko":
        return f"{day.year}년 {day.month}월 {day.day}일"
    month = MONTHS[language].split()[day.month - 1]
    pattern = {"de": "{0}. {1} {2}", "es": "{0} de {1} de {2}", "pt": "{0} de {1} de {2}"}.get(language, "{0} {1} {2}")
    return pattern.format(day.day, month, day.year)


def fill(text, **values):
    """Puts the values in the places written as {name}. Other braces stay as they are."""
    for name, value in values.items():
        text = text.replace("{" + name + "}", str(value))
    return text


def french_spaces(page):
    """In French a space that does not break goes before some signs. Tags, scripts and links are left alone."""
    parts = re.split(r"(<script.*?</script>|<[^>]+>)", page, flags=re.S)
    for index, part in enumerate(parts):
        if index % 2 == 0:
            parts[index] = re.sub(r" ([?!:;%»])", "\u00a0\\1", part).replace("« ", "«\u00a0")
    return "".join(parts)


def plain(text):
    """A text without tags, for the data that search engines read."""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", text))).strip()


def changed_on(*files):
    """The day of the last commit that has touched one of the files."""
    done = subprocess.run(["git", "log", "-1", "--format=%cs", "--", *files], cwd=ROOT, capture_output=True, text=True)
    return done.stdout.strip() or date.today().isoformat()


def absolute(path):
    """The full address of a page of this site. An address of another site stays as it is."""
    return urljoin(BASE + "/", path)


def head(*, language, og, title, description, path, picture, picture_text, styles, scripts, data, alternates=(), theme="#17488f", extra_styles=(), policy=None, embed=False, large=False):
    """Everything between <head> and </head>. With embed, another site can show only the tool of the page, at #embed."""
    identity = ""
    if embed:
        identity, extra_styles, scripts = ' id="embed"', [*extra_styles, "embed.css"], [*scripts, "embed.js"]
    address = f"{BASE}/{path}"
    lines = [
        "<!doctype html>",
        f'<html lang="{language}"{identity}>',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{html.escape(title)}</title>",
        f'<meta name="description" content="{html.escape(description)}">',
        f'<link rel="canonical" href="{address}">',
    ]
    page_type = "website"
    if large or path.startswith("librecodec/"):
        lines.append('<meta name="robots" content="max-image-preview:large">')
        if any(item.get("@type") == "TechArticle" for item in data):
            page_type = "article"
    if policy:
        lines.insert(4, f'<meta http-equiv="Content-Security-Policy" content="{html.escape(policy)}">')
    lines += [f'<link rel="alternate" hreflang="{code}" href="{absolute(other)}">' for code, other in alternates]
    lines += [
        f'<meta name="theme-color" content="{theme}">',
        '<meta name="referrer" content="strict-origin-when-cross-origin">',
        f'<meta property="og:type" content="{page_type}">',
        f'<meta property="og:locale" content="{og}">',
        '<meta property="og:site_name" content="tiadiff">',
        f'<meta property="og:title" content="{html.escape(title)}">',
        f'<meta property="og:description" content="{html.escape(description)}">',
        f'<meta property="og:url" content="{address}">',
        f'<meta property="og:image" content="{BASE}/assets/og/{picture}">',
        '<meta property="og:image:width" content="1280">',
        '<meta property="og:image:height" content="640">',
        f'<meta property="og:image:alt" content="{html.escape(picture_text)}">',
        '<meta name="twitter:card" content="summary_large_image">',
    ]
    lines += [f'<link rel="icon" href="/assets/{icon}">' for icon in styles[1:]]
    lines += [f'<link rel="stylesheet" href="/assets/{sheet}">' for sheet in (styles[0], *extra_styles)]
    lines += [f'<script defer src="/assets/{script}"></script>' for script in scripts]
    if data:
        text = json.dumps({"@context": "https://schema.org", "@graph": data}, ensure_ascii=False)
        lines.append('<script type="application/ld+json">' + text.replace("</", "<\\/") + "</script>")
    lines.append("</head>")
    return "\n".join(lines)


def write(output, path, page, changed, alternates=(), images=()):
    """Saves a page, and remembers it for the sitemap with the pictures that search engines should know."""
    target = output / path / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page.strip() + "\n", encoding="utf-8", newline="\n")
    PAGES.append((path, changed, alternates, images))


def question_data(questions):
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": plain(question), "acceptedAnswer": {"@type": "Answer", "text": plain(answer)}}
            for question, answer in questions
        ],
    }


def breadcrumbs(label, steps):
    """Use the same route for the reader and for the structured breadcrumb trail."""
    links = [f'<a href="/{html.escape(url)}">{html.escape(name)}</a>' for name, url in steps[:-1]]
    links.append(f'<span aria-current="page">{html.escape(steps[-1][0])}</span>')
    separator = '<span aria-hidden="true">›</span>'
    return f'<nav class="trail wrap" aria-label="{html.escape(label)}">{separator.join(links)}</nav>'


def path_data(*steps):
    """Where a page is, for the search engines that show it above the title."""
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": number, "name": name, "item": f"{BASE}/{path}"}
            for number, (name, path) in enumerate(steps, 1)
        ],
    }


# ---------------------------------------------------------------------------------------------------------------------
# LibreCodec

BLANK = (
    '<svg class="blank" viewBox="0 0 160 120" aria-hidden="true"><path d="M50 14h40l22 22v70H50z" fill="var(--sheet)"/>'
    '<path d="M90 14l22 22H90z" fill="var(--sheet-ink)"/><path d="M64 58h34M64 72h34M64 86h22" stroke="var(--sheet-ink)" '
    'stroke-width="5" stroke-linecap="round"/></svg>'
)
PLAY = '<circle cx="80" cy="60" r="21" fill="#fff" fill-opacity=".92"/><path d="M74 49v22l18-11z" fill="#17323f"/>'
PICTURES = [
    # Mountains behind a lake: a photo
    '<rect width="160" height="120" fill="#f7b267"/><circle cx="112" cy="40" r="15" fill="#fff1d0"/>'
    '<path d="M0 82l38-42 27 28 24-22 71 60v14H0z" fill="#5b5f97"/><path d="M0 92l52-26 44 26z" fill="#3d405b"/>'
    '<path d="M0 90h160v30H0z" fill="#e07a5f"/><path d="M18 102h60M92 109h46" stroke="#f7b267" stroke-width="3" stroke-linecap="round"/>',
    # A coast from above: a drone
    '<rect width="160" height="120" fill="#1c7c8c"/><path d="M160 0H84c-6 22 20 34 12 58s-34 34-22 62h86z" fill="#e9c98b"/>'
    '<path d="M160 0h-46c-8 24 18 38 10 62s-26 32-14 58h50z" fill="#4f8a4c"/>'
    '<path d="M78 0c-6 24 20 36 12 60s-34 32-22 60" fill="none" stroke="#dff5f3" stroke-width="5"/>' + PLAY,
    # A street at night: a film
    '<rect width="160" height="120" fill="#171c3a"/><circle cx="122" cy="28" r="12" fill="#f3e9c6"/>'
    '<path d="M0 120V66h26V44h26v40h20V34h30v50h22V58h36v62z" fill="#2c3466"/>'
    '<path d="M34 54h6M34 66h6M80 46h6M80 58h6M80 70h6M134 70h6M134 82h6" stroke="#f6c453" stroke-width="5"/>' + PLAY,
    # Somebody who talks: an interview
    '<rect width="160" height="120" fill="#c8553d"/><rect x="104" y="14" width="42" height="56" fill="#f28f3b"/>'
    '<g transform="translate(-19)"><circle cx="58" cy="50" r="19" fill="#ffd5c2"/><path d="M22 120c0-27 15-42 36-42s36 15 36 42z" fill="#2d3047"/>'
    '<path d="M39 46c0-14 8-21 19-21s20 8 19 20c-9-1-13-5-16-10-4 7-11 11-22 11z" fill="#3b2a26"/></g>' + PLAY,
    # A poster
    '<rect width="160" height="120" fill="#f2e8cf"/><circle cx="80" cy="60" r="40" fill="#386641"/>'
    '<path d="M80 20a40 40 0 0 1 0 80 20 20 0 0 1 0-40 20 20 0 0 0 0-40z" fill="#bc4749"/><circle cx="80" cy="40" r="7" fill="#f2e8cf"/>'
    '<circle cx="80" cy="80" r="7" fill="#f2e8cf"/>',
    # A match with subtitles: a recording from TV
    '<rect width="160" height="120" fill="#3f8f4f"/><path d="M0 0h32v120H0zM64 0h32v120H64zM128 0h32v120h-32z" fill="#38824a"/>'
    '<path d="M80 0v120M8 8h144v104H8z" fill="none" stroke="#e9f5e6" stroke-width="2.5"/><circle cx="80" cy="60" r="17" fill="none" '
    'stroke="#e9f5e6" stroke-width="2.5"/><rect x="30" y="88" width="100" height="19" rx="3" fill="#0b1115"/>'
    '<path d="M40 97.500h46M94 97.500h26" stroke="#ffe45c" stroke-width="4.500"/>',
]


class Codec:
    """The pages of LibreCodec in one language."""

    def __init__(self, module, release):
        self.module = module
        self.release = release
        self.code = module.LANGUAGE["code"]
        self.common = module.COMMON
        self.extra = handbook.guides(module, release)
        self.values = {
            "repo": REPO,
            "home": "/" + self.path("home"),
            "check": "/" + self.path("check"),
            "version": release["version"],
            "size": megabytes(release["size"], self.code),
            "date": long_date(CHECKED, self.code),
        }
        self.values["download"] = self.get_button("get")
        self.values["install"] = self.values["download"] + module.INSTALL.strip()

    def path(self, key):
        folder = "librecodec/" if self.code == "en" else f"librecodec/{self.code}/"
        slug = self.extra[key]["slug"] if key in self.extra else self.module.LANGUAGE["slugs"][key]
        return folder + (f"{slug}/" if slug else "")

    def text(self, value):
        return fill(value, **self.values)

    def page(self, key):
        if key in self.extra:
            return self.extra[key]
        return self.module.HOME if key == "home" else getattr(self.module, key.upper())

    def get_button(self, style="actions"):
        icon = (
            '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
            'stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12m-5-5 5 5 5-5M4 20h16"/></svg>'
        )
        common = self.common
        version = html.escape(common["version"])
        size = f'<span data-release-size>{megabytes(self.release["size"], self.code)}</span>'
        note = fill(common["download_note"], size=size)
        return (
            f'<div class="{style}"><a class="button" data-download="{self.release["version"]}" data-bytes="{self.release["size"]}" href="{self.release["url"]}">{icon} {common["download"]}</a>'
            f'<p class="under-button"><span data-version="{version}">{fill(common["version"], version=self.release["version"])}</span> · {note}</p></div>'
        )

    def route(self, key):
        steps = [("tiadiff", ""), ("LibreCodec", self.path("home"))]
        if key != "home":
            steps.append((self.page(key)["nav"], self.path(key)))
        return steps

    def top(self, key, siblings):
        common = self.common
        source = format_check.SOURCE if key == "check" else REPO
        guides = "".join(
            f'<a href="/{self.path(name)}"{" aria-current=page" if name == key else ""}>{self.page(name)["nav"]}</a>' for name in GUIDES
        )
        others = "".join(
            f'<li><a href="/{other.path(key)}" lang="{other.module.LANGUAGE["html"]}" hreflang="{other.module.LANGUAGE["html"]}">{other.module.LANGUAGE["name"]}</a></li>'
            for other in siblings
        )
        offers = {
            other.code: {"href": "/" + other.path(key), "text": other.module.LANGUAGE["hint"]} for other in siblings if other is not self
        }
        hint = ""
        if key != "check":
            languages = html.escape(json.dumps(offers, ensure_ascii=False))
            hint = f'<div class="hint" id="language-choice" hidden data-offers="{languages}"><p class="wrap"></p></div>'
        return f"""
<a class="skip" href="#main">{common["skip"]}</a>
<header class="top"><div class="wrap">
<a class="brand" href="/{self.path("home")}"><img src="/assets/librecodec.svg" width="34" height="34" alt=""> LibreCodec</a>
<nav aria-label="{common["guides"]}">{guides}<a href="{source}">{common["source"]}</a></nav>
<details class="languages"><summary aria-label="{common["languages"]}: {self.module.LANGUAGE["name"]}">{self.module.LANGUAGE["name"]}</summary><ul>{others}</ul></details>
</div></header>
{hint}
{breadcrumbs(common["navigation"], self.route(key))}"""

    def bottom(self, key, siblings):
        common = self.common
        repo = format_check.SITE_REPO if key == "check" else REPO
        licence = "" if key == "check" else f"""<p>{common["footer_licence"]} {common["footer_patents"]}</p>
<p>{common["footer_trademark"]}</p>"""
        others = "".join(
            f'<li><a href="/{other.path(key)}" lang="{other.module.LANGUAGE["html"]}">{other.module.LANGUAGE["name"]}</a></li>' for other in siblings
        )
        return f"""
<footer class="bottom"><div class="wrap">
<ul><li><a href="{repo}">{common["source"]}</a></li><li><a href="{repo}/issues">{common["footer_problem"]}</a></li><li><a href="/">{common["footer_projects"]}</a></li></ul>
{licence}
<ul>{others}</ul>
</div></footer>
</body>
</html>"""

    def software_data(self):
        return {
            "@type": "SoftwareApplication",
            "@id": f"{BASE}/librecodec/#program",
            "name": "LibreCodec",
            "alternateName": "HEVC, HEIC, & More LibreCodec",
            "url": f"{BASE}/{self.path('home')}",
            "description": self.module.HOME["description"],
            "applicationCategory": "MultimediaApplication",
            "operatingSystem": "Windows 11, Windows 10 version 1809 or later, 64-bit",
            "softwareVersion": self.release["version"],
            "datePublished": self.release["date"],
            "downloadUrl": self.release["url"],
            "fileSize": f"{megabytes(self.release['size'])} MB",
            "license": "https://opensource.org/license/mit",
            "isAccessibleForFree": True,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "author": AUTHOR,
            "sameAs": REPO,
            "image": f"{BASE}/assets/og/librecodec-{self.code}.png",
        }

    def alternates(self, key, siblings):
        found = [("pt" if other.code == "pt" else other.module.LANGUAGE["html"], other.path(key)) for other in siblings]
        return found + [("x-default", siblings[0].path(key))]

    def questions(self, items):
        return "".join(f"<div><h3>{question}</h3><p>{self.text(answer)}</p></div>" for question, answer in items)

    def check_link(self, key=None):
        name = self.page(key)["check_link"] if key else self.module.CHECK["link"]
        return (f'<a class="format-link" href="/{self.path("check")}">{html.escape(name)} '
                '<span aria-hidden="true">→</span></a>')

    def make_checker(self, siblings):
        texts = self.module.CHECK
        language = self.module.LANGUAGE["html"]
        path = self.path("check")
        url = BASE + "/" + path
        picture = f"format-check-{self.code}.png"
        data = [
            {
                "@type": "WebApplication", "name": texts["nav"], "url": url,
                "inLanguage": language, "description": texts["description"], "author": AUTHOR,
                "image": f"{BASE}/assets/og/{picture}", "applicationCategory": "MultimediaApplication",
                "operatingSystem": "Any", "browserRequirements": "JavaScript, File API, Blob.arrayBuffer",
                "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            },
            path_data(*self.route("check")),
            question_data(texts["faq"]),
        ]
        languages = self.alternates("check", siblings)
        page = head(
            language=language, og=self.module.LANGUAGE["og"], title=texts["title"], description=texts["description"],
            path=path, picture=picture, picture_text=texts["h1"], styles=["librecodec.css", "librecodec.svg"],
            extra_styles=["format-check.css"], scripts=["format-check.js"], data=data, alternates=languages,
            policy=format_check.POLICY, embed=True)
        page += '<body class="format-page">' + self.top("check", siblings)
        page += format_check.body(self, PICTURES[0], PICTURES[1])
        page += self.bottom("check", siblings)
        return page, languages

    def make_home(self, siblings):
        home, common = self.module.HOME, self.common
        files = "".join(
            f'<li class="file"><span class="thumb">{BLANK}<svg class="full" viewBox="0 0 160 120" aria-hidden="true">{picture}</svg></span>'
            f'<span class="name">{name}</span><span class="kind">{kind}</span>'
            f'<span class="states"><span class="before">{before}</span><span class="after">{after}</span></span></li>'
            for picture, (name, kind, before, after) in zip(PICTURES, home["demo"], strict=True)
        )
        formats = "".join(f"<div><dt>{name}</dt><dd>{what}</dd></div>" for name, what in home["formats"])
        limits = "".join(f"<li>{item}</li>" for item in home["limits"])
        numbers = {
            "en": ("985", "3,875"), "de": ("985", "3.875"), "it": ("985", "3.875"), "es": ("985", "3875"),
            "fr": ("985", "3\u202f875"), "pt": ("985", "3.875"), "ja": ("985", "3,875"), "pl": ("985", "3875"),
            "ko": ("985", "3,875"), "nl": ("985", "3.875"),
        }
        alone, together = numbers[self.code]
        data = [
            self.software_data(),
            {
                "@type": "WebPage", "url": f"{BASE}/{self.path('home')}", "name": home["title"],
                "description": home["description"], "inLanguage": self.module.LANGUAGE["html"],
                "isPartOf": {"@id": SITE_ID}, "mainEntity": {"@id": f"{BASE}/librecodec/#program"},
            },
            path_data(*self.route("home")),
            question_data([(question, self.text(answer)) for question, answer in home["faq"]]),
        ]
        alternates = self.alternates("home", siblings)
        page = head(
            language=self.module.LANGUAGE["html"], og=self.module.LANGUAGE["og"], title=home["title"], description=home["description"],
            path=self.path("home"), picture=f"librecodec-{self.code}.png", picture_text=home["h1"], styles=["librecodec.css", "librecodec.svg"],
            scripts=["librecodec.js", "release.js"], data=data, alternates=alternates)
        page += f"""
<body>{self.top("home", siblings)}
<main id="main">
<section class="hero"><div class="wrap">
<div><h1>{home["h1"]}</h1><p class="lead">{home["lead"]}</p>{self.get_button()}<p class="check-shortcut">{self.check_link()}</p></div>
<div class="demo" role="group" aria-label="{html.escape(home["demo_label"])}">
<div class="demo-switch"><input type="radio" name="demo" id="demo-alone"><label for="demo-alone">{home["demo_alone"]}</label><input type="radio" name="demo" id="demo-with" checked><label for="demo-with">{home["demo_with"]}</label></div>
<script>if(!matchMedia('(prefers-reduced-motion: reduce)').matches&&CSS.supports('selector(:has(a))')){{document.getElementById('demo-alone').checked=true;document.documentElement.dataset.demo='plays'}}</script>
<ul class="files">{files}</ul>
<p class="demo-note">{home["demo_note"]}</p>
</div>
</div></section>
<section class="section tinted" id="install"><div class="wrap">
<div class="install">
<div><h2>{home["install_title"]}</h2>{self.module.INSTALL.strip()}</div>
<div><h2>{home["install_other_title"]}</h2><p>{home["install_other"]}</p>
<div class="command"><code id="command">{html.escape(COMMAND)}</code><button type="button" data-copy="command" data-done="{common["copied"]}" hidden>{common["copy"]}</button></div>
<p>{home["install_remove"]}</p></div>
</div>
</div></section>
<section class="section" id="formats"><div class="wrap">
<h2>{home["formats_title"]}</h2>
<dl class="formats">{formats}</dl>
<p><a href="/{self.path('sound')}#ac3">{home["sound_link"]}</a></p>
</div></section>
{handbook.contents(self)}
<section class="section tinted"><div class="wrap">
<h2>{home["proof_title"]}</h2>
<p class="small">{home["proof_text"]}</p>
<div class="bars">
<div><div class="bar-label"><span>{home["proof_alone"]}</span><b>{alone}</b></div><div class="bar"><span style="width:25.2%"></span></div></div>
<div><div class="bar-label"><span>{home["proof_with"]}</span><b>{together}</b></div><div class="bar with"><span style="width:99.1%"></span></div></div>
</div>
<p class="small">{self.text(home["proof_note"])}</p>
</div></section>
<section class="section"><div class="wrap two">
<div><h2>{home["limits_title"]}</h2><ul class="plain">{limits}</ul></div>
<div><h2>{home["updates_title"]}</h2><p>{home["updates"]}</p></div>
</div></section>
<section class="section tinted"><div class="wrap two">
<div><h2>{common["questions"]}</h2><div class="questions">{self.questions(home["faq"])}</div></div>
<div><h2>{common["guides"]}</h2><ul class="more">{"".join(f'<li><a href="/{self.path(key)}">{self.page(key)["h1"]}</a></li>' for key in ALL_GUIDES)}</ul></div>
</div></section>
<div class="section"><p class="wrap"><a href="{REPO}"><span aria-hidden="true">☆</span> {catalog.BOOKMARK[self.code]}</a></p></div>
</main>{self.bottom("home", siblings)}"""
        return page, alternates

    def make_guide(self, key, siblings):
        guide, common = self.page(key), self.common
        picture = f"guide-{key}.png"
        reviewed = CHECKED_LATER.get(key, CHECKED)
        if key in self.extra:
            reviewed = HANDBOOK_CHECKED
        data = [
            {
                "@type": "TechArticle",
                "headline": guide["title"],
                "description": guide["description"],
                "url": f"{BASE}/{self.path(key)}",
                "inLanguage": self.module.LANGUAGE["html"],
                "dateModified": reviewed.isoformat(),
                "author": AUTHOR,
                "image": f"{BASE}/assets/og/{picture}",
                "mainEntityOfPage": f"{BASE}/{self.path(key)}", "isPartOf": {"@id": SITE_ID},
                "about": {"@id": f"{BASE}/librecodec/#program", "name": "LibreCodec", "url": f"{BASE}/{self.path('home')}"},
                "citation": [address for _, address in guide["sources"]],
            },
            path_data(*self.route(key)),
            question_data([(question, self.text(answer)) for question, answer in guide["faq"]]),
        ]
        alternates = self.alternates(key, siblings)
        related = handbook.RELATED.get(key, ALL_GUIDES)
        others = "".join(f'<li><a href="/{self.path(name)}">{self.page(name)["h1"]}</a></li>' for name in related if name != key)
        shortcut = ""
        if key == "sound":
            others += f"<li>{self.check_link()}</li>"
        elif key not in self.extra:
            shortcut = self.check_link(key)
        if self.extra:
            others += f'<li><a href="/{self.path("home")}#file-guides">{self.module.WORKSHOP["index"]}</a></li>'
        sources = "".join(f'<li><a href="{address}">{name}</a></li>' for name, address in guide["sources"])
        page = head(
            language=self.module.LANGUAGE["html"], og=self.module.LANGUAGE["og"], title=guide["title"], description=guide["description"],
            path=self.path(key), picture=picture, picture_text=f"LibreCodec · {guide['h1']}", styles=["librecodec.css", "librecodec.svg"],
            scripts=["librecodec.js", "release.js"], data=data, alternates=alternates)
        page += f"""
<body>{self.top(key, siblings)}
<main id="main" class="wrap"><article class="article">
<h1>{guide["h1"]}</h1>
<div class="answer"><p class="label">{common["short_answer"]}</p><p>{guide["answer"]}</p></div>
{shortcut}
{self.text(guide["body"]).strip()}
<h2>{common["questions"]}</h2>
<div class="questions">{self.questions(guide["faq"])}</div>
<h2>{common["more_guides"]}</h2>
<ul class="more">{others}</ul>
<div class="sources"><p>{common["sources"]} · {fill(common["checked"], date=long_date(reviewed, self.code))}</p><ul>{sources}</ul></div>
</article></main>{self.bottom(key, siblings)}"""
        return page, alternates


def make_librecodec(output, release):
    family = [Codec(import_module(f"content.librecodec_{code}"), release) for code in LANGUAGES]
    if handbook.enabled(release):
        handbook.copy_examples(output)
    handbook_date = changed_on("content/handbook.py", "content/examples") if handbook.enabled(release) else ""
    shared_check = changed_on("content/format_check.py", "assets/format-check.js", "assets/format-check.css")
    for codec in family:
        changed = changed_on(f"content/librecodec_{codec.code}.py")
        checker, alternates = codec.make_checker(family)
        if codec.code == "fr":
            checker = french_spaces(checker)
        write(output, codec.path("check"), checker, max(changed, shared_check), alternates)
        for key in ["home", *ALL_GUIDES, *codec.extra]:
            page, alternates = codec.make_home(family) if key == "home" else codec.make_guide(key, family)
            modified = max(changed, handbook_date, release["date"])
            if key == "home":
                modified = max(modified, changed_on("content/home.py"))
            write(output, codec.path(key), french_spaces(page) if codec.code == "fr" else page, modified, alternates)


# ---------------------------------------------------------------------------------------------------------------------
# The calculators for riders


def euro(value):
    """An amount as it is written in Italian, without cents."""
    return f"{round(value):,}".replace(",", ".") + "\u00a0€"


def make_examples(rider):
    rows = []
    for gross in (800, 1200, 1600, 2000, 2500, 3000):
        income = gross * rider.PROFIT
        inps = income * rider.INPS_FULL
        start, full = ((income - inps) * rate for rate in (rider.TAX_START, rider.TAX_FULL))
        rows.append(
            f"<tr><th>{euro(gross)}</th><td>{euro(inps)}</td><td>{euro(start)}</td><td><strong>{euro(gross - inps - start)}</strong></td>"
            f"<td>{euro(full)}</td><td><strong>{euro(gross - inps - full)}</strong></td></tr>")
    return (
        '<div class="table"><table class="numbers"><thead><tr><th>Incasso</th><th>INPS</th><th>Imposta 5%</th><th>Restano</th>'
        "<th>Imposta 15%</th><th>Restano</th></tr></thead><tbody>" + "".join(rows) + "</tbody></table></div>")


def make_form(rider, kind):
    labels = rider.LABELS

    def number(name, label, unit, value, hint=""):
        described = f' aria-describedby="{name}-hint"' if hint else ""
        note = f'<p class="hint" id="{name}-hint">{hint}</p>' if hint else ""
        return (
            f'<div class="field"><label for="{name}">{label}</label><div class="box"><input id="{name}" name="{name}" type="text" inputmode="decimal" '
            f'autocomplete="off" value="{value}"{described}><span>{unit}</span></div>{note}</div>')

    def choice(name, value, label, checked=False):
        return f'<label class="choice"><input type="radio" name="{name}" value="{value}"{" checked" if checked else ""}> <span>{label}</span></label>'

    rates = {"profit": rider.PROFIT, "withholding": rider.WITHHOLDING}
    parts = [
        f"<form class=\"fields\" id=\"calculator\" data-kind=\"{kind}\" data-per-hour=\"{labels['per_hour']}\" data-rates='{json.dumps(rates)}'>",
        number("gross", labels["gross"], "€", "1.400,00" if kind == "vat" else "600,00"),
        '<div class="pair">',
        number("distance", labels["distance"], "km", "1.100" if kind == "vat" else "450"),
        number("economy", labels["economy"], "km/l", "35"),
        number("price", labels["price"], "€/l", "1,75"),
        "</div>",
        f'<label class="choice"><input type="checkbox" name="electric"> <span>{labels["electric"]}</span></label>',
    ]
    if kind == "vat":
        parts += [
            f"<fieldset><legend>{labels['tax']}</legend>", choice("tax", rider.TAX_START, labels["tax_start"], True), choice("tax", rider.TAX_FULL, labels["tax_full"]), "</fieldset>",
            f"<fieldset><legend>{labels['inps']}</legend>", choice("inps", rider.INPS_FULL, labels["inps_full"], True), choice("inps", rider.INPS_REDUCED, labels["inps_reduced"]),
            choice("inps", "fixed", labels["inps_fixed"]),
            '<div id="inps-amount" hidden>', number("inpsFixed", labels["inps_amount"], "€", ""), "</div></fieldset>",
        ]
    parts += [number("hours", labels["hours"], "h", "", labels["hours_hint"]), f'<button class="reset" type="reset">{labels["reset"]}</button>', "</form>"]
    return "\n".join(parts)


def make_outcome(rider, kind):
    labels = rider.LABELS
    second = ("set_aside", "aside") if kind == "vat" else ("transfer", "transfer")
    rows = [("", "row_gross", "gross"), ("fuel", "row_fuel", "fuel")]
    rows += [("inps", "row_inps", "inps"), ("tax", "row_tax", "tax")] if kind == "vat" else [("tax", "row_withholding", "tax")]
    rows += [("net total", "row_net", "net-row")]
    strip = "".join(f'<i class="{name}"></i>' for name in (["net", "fuel", "inps", "tax"] if kind == "vat" else ["net", "fuel", "tax"]))
    return f"""
<div class="outcome">
<div class="result" aria-live="polite">
<p class="label">{labels["result"]}</p><p class="big" data-out="net">–</p><p class="hour" data-out="hour"></p>
<p class="aside"><span>{labels[second[0]]}</span><b data-out="{second[1]}">–</b></p>
</div>
<div class="split"><div class="strip" aria-hidden="true">{strip}</div>
<ul class="rows">{"".join(f'<li class="{style}"><span>{labels[label]}</span><b data-out="{name}">–</b></li>' for style, label, name in rows)}</ul>
<p class="estimate">{labels["estimate"]}</p><noscript><p class="estimate">{labels["no_script"]}</p></noscript></div>
</div>"""


def make_rider(output):
    rider = import_module("content.rider")
    changed = changed_on("content/rider.py", "assets/rider.js")
    checked = long_date(date.fromisoformat(rider.CHECKED), "it")
    pairs = [(rider.VAT, "vat", rider.OCCASIONAL), (rider.OCCASIONAL, "occasional", rider.VAT)]
    for page_text, kind, other in pairs:
        path = page_text["path"] + "/"
        label = "Rider con partita IVA" if kind == "vat" else "Rider con prestazione occasionale"
        steps = [("tiadiff", ""), (label, path)]
        data = [
            path_data(*steps),
            {
                "@type": "WebApplication",
                "name": page_text["title"],
                "url": f"{BASE}/{path}",
                "description": page_text["description"],
                "applicationCategory": "FinanceApplication",
                "operatingSystem": "Any",
                "browserRequirements": "JavaScript",
                "inLanguage": "it",
                "isAccessibleForFree": True,
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
                "dateModified": rider.CHECKED,
                "author": AUTHOR,
            },
            question_data(page_text["faq"]),
        ]
        current = ' aria-current="page"'
        sources = "".join(f'<li><a href="{address}">{name}</a></li>' for name, address in page_text["sources"])
        questions = "".join(f"<div><h3>{question}</h3><p>{answer}</p></div>" for question, answer in page_text["faq"])
        page = head(
            language="it", og="it_IT", title=page_text["title"], description=page_text["description"], path=path, picture="rider.png",
            picture_text=page_text["h1"], styles=["rider.css", "rider.svg"], scripts=["rider.js"], data=data, theme="#1b2124", embed=True)
        page += f"""
<body>
<a class="skip" href="#main">Vai al contenuto</a>
<header class="top"><div class="wrap"><a class="brand" href="/{rider.VAT["path"]}/">Quanto resta a un rider</a>
<a href="/{rider.VAT["path"]}/"{current if kind == "vat" else ""}>Partita IVA</a><a href="/{rider.OCCASIONAL["path"]}/"{current if kind != "vat" else ""}>Prestazione occasionale</a></div></header>
{breadcrumbs("Percorso", steps)}
<main id="main" class="wrap">
<div class="intro"><h1>{page_text["h1"]}</h1><p class="lead">{page_text["lead"]}</p></div>
<div class="calculator">{make_form(rider, kind)}{make_outcome(rider, kind)}</div>
<p>{page_text["other_text"]} <a href="/{other["path"]}/">{page_text["other_link"]}</a>.</p>
<div class="text">{fill(page_text["body"], examples=make_examples(rider)).strip()}
<h2>Domande frequenti</h2><div class="questions">{questions}</div></div>
<section class="app"><div><h2>{page_text["app_title"]}</h2><p>{page_text["app_text"]}</p><p><a href="{page_text["app_link"]}">Vai al programma per Windows</a></p></div>
<img src="/assets/{page_text["app_image"]}" width="{page_text["app_size"][0]}" height="{page_text["app_size"][1]}" loading="lazy" alt="{html.escape(page_text["app_alt"])}"></section>
<div class="sources"><p>Fonti. Aliquote e regole verificate il {checked}.</p><ul>{sources}</ul></div>
</main>
<footer class="bottom"><div class="wrap"><p>Progetto indipendente, non affiliato a Deliveroo, Glovo o Uber Eats. Le stime servono a organizzarsi e non sostituiscono un consulente.</p>
<p><a href="https://github.com/tiadiff/tiadiff.github.io">Codice sorgente</a> · <a href="/">Gli altri programmi di tiadiff</a></p></div></footer>
</body>
</html>"""
        write(output, path, page, changed)


# ---------------------------------------------------------------------------------------------------------------------
# The first page, and what the search engines read


def destination(tool):
    if tool.path.startswith("/"):
        return tool.path
    return catalog.GITHUB + tool.repo + (tool.path or "/releases/latest")


def size_label(size):
    if size < 1_000:
        return f"{size} bytes"
    if size < 1_000_000:
        return f"{size / 1_000:.0f} kB"
    return f"{size / 1_000_000:.1f} MB"


def masthead(detail=False, language="en"):
    words = WORDS[language]
    back = f'<a href="/">{icon("back")} {words["all"]}</a>' if detail else ""
    italian = "" if detail else f'<a lang="it" hreflang="it" href="{catalog.ITALIAN}">Italiano</a>'
    return f"""
<body>
<a class="skip" href="#main">{words["skip"]}</a>
<header class="bar"><nav class="wrap" aria-label="{words["menu"]}">
<a class="brand" href="/"><img src="/assets/tiadiff.svg" alt="" width="34" height="34">tiadiff</a>
{back}<a class="profile" href="{AUTHOR['url']}">GitHub {icon("outside")}</a>{italian}
</nav></header>"""


def site_footer(language="en"):
    words = WORDS[language]
    return f"""
<footer class="wrap"><a href="/">tiadiff · {words["all"]}</a>
<a href="{catalog.GITHUB}tiadiff.github.io">{words["site"]} {icon("outside")}</a></footer>
</body>
</html>"""


def catalog_card(tool, release):
    esc = html.escape
    url, source = destination(tool), catalog.GITHUB + tool.repo
    featured = source == REPO
    mark = '<img src="/assets/librecodec.svg" width="38" height="38" alt="">' if featured else icon(tool.icon)
    extra, art, local_check = "", "", ""
    terms = tool.terms
    if featured:
        slug = import_module("content.librecodec_en").LANGUAGE["slugs"]["check"]
        local_check = f'<a href="/librecodec/{slug}/">Check a photo or video {icon("arrow")}</a>'
        if handbook.enabled(release):
            local_check += f'<a href="/librecodec/#file-guides">Guides by file type {icon("arrow")}</a>'
            terms += " raw photos proraw dng cr3 nef arw thumbnails word excel powerpoint docx xlsx pptx cad step stl 3mf midi karaoke kar av2"
        if not release["url"].startswith(REPO + "/releases/download/"):
            raise ValueError("Expected a LibreCodec release on GitHub")
        extra = f"""<div class="primary-action">
<a class="button" href="{esc(release['url'])}" data-download="{release['version']}" data-bytes="{release['size']}">{icon('download')} Download for Windows</a>
<span><span data-version="v{{version}}">v{esc(release['version'])}</span> · ZIP · <span data-release-size>{megabytes(release['size'])}</span> MB</span></div>"""
        art = f"""<div class="media-stack" aria-hidden="true">
<div><svg viewBox="0 0 160 120">{PICTURES[0]}</svg>HEIC</div>
<div><svg viewBox="0 0 160 120">{PICTURES[1]}</svg>HEVC</div></div>"""
    if tool.repo == "IT_Deliveroo-Rider-P.IVA":
        extra = f"""<div class="variants">
<a href="/calcolo-tasse-rider/prestazione-occasionale/">Prestazione occasionale</a>
<a href="{catalog.GITHUB}IT_Deliveroo-Rider-PrestazioneOccasionale">GitHub<span class="sr"> · Prestazione occasionale</span></a></div>"""
    arrow = icon("arrow" if tool.path.startswith("/") else "outside")
    return f"""
<li class="card{' feature' if featured else ''}" lang="{tool.language}" data-repo="{tool.repo}"
    data-groups="{tool.filters}" data-terms="{esc(terms)}">
<div class="platform"><span class="tile {tool.icon}">{mark}</span>{esc(tool.platform)}</div>
<h2><a href="{esc(url)}">{esc(tool.name)}</a></h2><p>{esc(tool.summary)}</p>
{art}{extra}
<div class="card-links"><a href="{esc(url)}">{esc(tool.action)} {arrow}</a>{local_check}
<a class="repo" href="{source}">GitHub<span class="sr"> · {esc(tool.name)}</span></a></div>
</li>"""


def make_home(output, release):
    items = []
    for position, tool in enumerate(catalog.TOOLS, 1):
        address = destination(tool)
        items.append({
            "@type": "ListItem", "position": position, "name": tool.name,
            "url": BASE + address if address.startswith("/") else address,
        })
    data = [
        {
            "@type": "WebSite", "@id": SITE_ID, "name": "tiadiff", "alternateName": "tiadiff.github.io",
            "url": BASE + "/", "inLanguage": LANGUAGES, "author": AUTHOR,
        },
        {
            "@type": "CollectionPage", "name": catalog.TITLE, "url": BASE + "/", "inLanguage": "en",
            "description": catalog.DESCRIPTION, "isPartOf": {"@id": SITE_ID}, "mainEntity": {"@id": BASE + "/#projects"},
        },
        {"@type": "ItemList", "@id": BASE + "/#projects", "numberOfItems": len(items), "itemListElement": items},
    ]
    languages = [("en", ""), ("it", catalog.ITALIAN), ("x-default", "")]
    page = head(
        language="en", og="en_US", title=catalog.TITLE, description=catalog.DESCRIPTION,
        path="", picture="home.png", picture_text=catalog.H1, theme="#103044",
        styles=["home.css", "tiadiff.svg"], scripts=["home.js", "release.js"], data=data, alternates=languages)
    tabs = "".join(
        f'<button type="button" data-filter="{key}" aria-pressed="{str(key == "all").lower()}">{html.escape(name)}</button>'
        for key, name in catalog.FILTERS)
    cards = "".join(catalog_card(tool, release) for tool in catalog.TOOLS)
    page += masthead() + f"""
<main id="main" class="wrap">
<div class="intro">
<div><h1>{catalog.H1}</h1>
<p>Find Windows and Mac apps, browser tools and 3D printing projects. Check requirements before downloading from GitHub.</p></div>
<label class="search" hidden>{icon('search')}<span class="sr">Search projects</span>
<input type="search" id="search" placeholder="Search apps or tasks" autocomplete="off" aria-controls="projects"></label>
</div>
<div class="filters" hidden><div role="group" aria-label="Filter projects">{tabs}</div>
<span role="status" id="count">{len(items)} projects</span></div>
<ul class="catalog" id="projects">{cards}</ul>
<div hidden id="empty"><h2>No matches</h2><p>Try another name or choose a different category.</p>
<button type="button" class="button" id="clear">Show all projects</button></div>
<p class="save">{icon('star')} <span>Want to find a project again? Open its GitHub link and select <strong>Star</strong>.</span></p>
</main>""" + site_footer()
    write(output, "", page, max(changed_on("content/home.py"), release["date"]), languages)
    tools = {tool.repo: tool for tool in catalog.TOOLS}
    for repo, app in APPS.items():
        make_app(output, tools[repo], app, tools)
    make_model_guide(output)
    make_printer_hub(output, tools)


def catalog_record(tool, release):
    """One project as data, with the same destination and reviewed files as its card and its guide."""
    source = catalog.GITHUB + tool.repo
    note, version, files = "", "", []
    if source == REPO:
        version = release["version"]
        files = [("Download for Windows", release["url"], release["size"])]
    elif tool.repo in APPS:
        app = APPS[tool.repo]
        note = app["note"] if tool.repo in catalog.ITALIAN_NOTES and not app.get("generated") else ""
        version = app.get("tag", "")
        files = [(label, f"{source}/releases/download/{version}/{name}", size) for label, name, size in app.get("files", [])]
    return {
        "name": tool.name, "repo": tool.repo, "icon": tool.icon, "platform": tool.platform, "groups": tool.filters.split(),
        "summary": tool.summary, "terms": tool.terms, "language": tool.language, "action": tool.action,
        "url": absolute(destination(tool)), "note": note, "version": version,
        "files": [{"label": label, "url": url, "bytes": size} for label, url, size in files],
    }


def make_catalog_data(output, release):
    """The catalog without the page, for the site in Italian that shows the same projects in its own style."""
    data = {"projects": [catalog_record(tool, release) for tool in catalog.TOOLS]}
    (output / "catalog.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


def make_model_guide(output):
    data = [path_data(("All projects", ""), ("SPARKX i7 CAD files", sparkx.PATH)), *sparkx.model_data(BASE, AUTHOR)]
    page = head(
        language="en", og="en_US", title=sparkx.TITLE, description=sparkx.DESCRIPTION, path=sparkx.PATH,
        picture="sparkx-i7-cad.png", picture_text="SPARKX i7 with and without CFS Nano",
        styles=["home.css", "tiadiff.svg"], extra_styles=["guide-extras.css"], scripts=[], data=data, theme="#103044")
    page += masthead(True) + sparkx.body(size_label, icon) + site_footer()
    write(output, sparkx.PATH, page, changed_on("content/sparkx.py", sparkx.PREVIEW.lstrip("/")))


def make_printer_hub(output, tools):
    addresses = [(tools[repo].name, absolute(destination(tools[repo]))) for _, repo in sparkx_i7.TASKS]
    data = [path_data(("All projects", ""), (sparkx_i7.LIST, sparkx_i7.PATH)), sparkx_i7.hub_data(BASE, AUTHOR, addresses)]
    page = head(
        language="en", og="en_US", title=sparkx_i7.TITLE, description=sparkx_i7.DESCRIPTION, path=sparkx_i7.PATH,
        picture="sparkx-i7.png", picture_text=sparkx_i7.LIST + ": tools, models, guides and fixes",
        styles=["home.css", "tiadiff.svg"], extra_styles=["guide-extras.css"], scripts=[], data=data, theme="#103044")
    page += masthead(True) + sparkx_i7.body(tools, destination, icon, guide_extras.table) + site_footer()
    write(output, sparkx_i7.PATH, page, changed_on("content/sparkx_i7.py"))


def download_button(url, text, detail, size=None):
    count = f' data-bytes="{size}"' if size else ""
    return (f'<a class="button" href="{html.escape(url)}"{count}>{icon("download")}<span>{html.escape(text)}'
            f"<small>{html.escape(detail)}</small></span></a>")


def drafted_data(tool, app, image):
    """What search engines can also know about a guide drafted from a README: every value is visible on its page."""
    repo = catalog.GITHUB + tool.repo
    data = {
        "datePublished": app.get("published"), "screenshot": BASE + image if "/apps/" in image else None,
        "license": f"https://spdx.org/licenses/{app['licence']}.html" if "licence" in app else None,
        "releaseNotes": f"{repo}/releases/tag/{app['tag']}" if "tag" in app else None,
        "keywords": ", ".join(topic.replace("-", " ") for topic in app.get("keywords", [])) or None,
        "featureList": [f"{head}: {text}" if head else text for head, text in app.get("features", [])] or None,
        "softwareRequirements": ", ".join(name for name, _ in guide_extras.required(app)) or None,
    }
    if len(app.get("files", [])) == 1:
        data["fileSize"] = size_label(app["files"][0][2])
    return data


def linked_from(tool, app):
    """New projects that are like this one. Their pages need links from the pages that search engines already know."""
    return [repo for repo in auto.new_projects(catalog.AUTO)
            if repo != tool.repo and repo not in app["related"] and tool.repo in APPS.get(repo, {}).get("related", [])][:2]


def make_app(output, tool, app, tools):
    """Keep the download links and structured data tied to the same reviewed files."""
    esc = html.escape
    repo = catalog.GITHUB + tool.repo
    slug, path, words = app["slug"], app["slug"] + "/", WORDS[tool.language]
    urls, buttons = [], []
    if "files" in app:
        for label, filename, size in app["files"]:
            url = f"{repo}/releases/download/{app['tag']}/{filename}"
            urls.append(url)
            text = label if label.startswith(("Download", "Scarica")) else "Download · " + label
            kind = filename.rsplit(".", 1)[1].upper()
            buttons.append(download_button(url, text, f"{kind} · {size_label(size)}", size))
        about = f"""<a href="{repo}/releases/tag/{esc(app['tag'])}">{words["release"]} {esc(app['tag'])}</a>
<a href="{repo}/releases/latest">{words["latest"]} {icon('outside')}</a>"""
    else:
        # No release to offer: the code of the branch is what has to be installed.
        urls.append(f"{repo}/archive/refs/heads/{app['branch']}.zip")
        buttons.append(download_button(urls[0], app["button"], "ZIP · GitHub"))
        about = f"""<a href="{repo}">{words["code"]} {icon('outside')}</a>"""
    image = f"/assets/apps/{slug}.webp" if "dimensions" in app else f"/assets/og/{slug}.png"
    image = "/assets/" + app["image"] if "image" in app else image
    special = guide_extras.own(app)
    program = {
        "@type": app.get("kind", "SoftwareApplication"), "name": tool.name, "url": BASE + "/" + path,
        "description": tool.summary, "applicationCategory": app["category"], "author": AUTHOR,
        "operatingSystem": app["platform"], "softwareVersion": app.get("tag"), "downloadUrl": urls,
        "image": BASE + image, "sameAs": repo, "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
    }
    if app.get("generated"):
        program.update(drafted_data(tool, app, image))
    data = [
        path_data((words["all"], ""), (tool.name, path)),
        {key: value for key, value in program.items() if value is not None},
    ]
    asked = [item for item in [app["tip"], *app.get("questions", [])] if item[0].endswith("?")]
    if app.get("questions"):
        data.append(question_data(asked))
    extras = ["guide-extras.css"] if guide_extras.required(app) or "facts" in app else []
    page = head(
        language=tool.language, og=words["locale"], title=app["title"], description=app["description"], path=path,
        picture=app.get("cover", slug + ".png"), picture_text=tool.name + " · " + app["subtitle"],
        styles=["home.css", "tiadiff.svg"], extra_styles=extras, scripts=guide_extras.SCRIPTS.get(special, []),
        data=data, theme="#103044", policy=guide_extras.POLICIES.get(special), large=bool(app.get("generated")))
    steps = "".join(
        f'<li><h3>{esc(label)}</h3>{f"<p>{esc(body)}</p>" if body else ""}{"".join(map(guide_extras.commands, typed))}</li>'
        for label, body, *typed in app["steps"])
    question, answer = app["tip"]
    help_label, help_suffix = app["help"]
    others = [
        (tools[other].name, destination(tools[other]), tools[other].summary) if isinstance(other, str) else other
        for other in [*app["related"], *linked_from(tool, app)]]
    related = "".join(
        f'<li><a href="{esc(url)}">{esc(name)} {icon("arrow")}</a><p>{esc(text)}</p></li>' for name, url, text in others)
    page += masthead(True, tool.language) + f"""
<main id="main" class="wrap app">
<div class="overview">
<div><p class="platform"><span class="tile {tool.icon}">{icon(tool.icon)}</span>{esc(app['platform'])} · {esc(app.get('availability', words["free"]))}</p>
<h1>{esc(tool.name)}</h1><p class="tagline">{esc(app['subtitle'])}</p><p>{esc(app['intro'])}</p>{guide_extras.shortcut(special)}</div>
{guide_extras.media(app, image)}
<section class="download-panel" aria-labelledby="choose">
<p class="note"><strong>{app.get("before", words["before"])}</strong> {esc(app['note'])}</p>
<h2 id="choose">{esc(app['choice'])}</h2><p>{esc(app['hint'])}</p>{guide_extras.requirements(app)}
<div class="choices">{''.join(buttons)}</div>
<p class="release">{about}</p>
</section></div>
<div class="guidance"><section><h2>{words["steps"]}</h2><ol>{steps}</ol>
<a href="{esc(repo + help_suffix)}">{esc(help_label)} {icon('outside')}</a></section>
<aside><h2>{esc(question)}</h2><p>{esc(answer)}</p>
<nav aria-label="{words["project"]}"><a href="{repo}">{icon('star')} {fill(words["star"], name=esc(tool.name))}</a>
<a href="{repo}">{words["source"]}</a><a href="{repo}/issues">{words["issue"]}</a></nav></aside></div>{guide_extras.points(app, "features", words["features"])}{guide_extras.facts(app, words["from"], "table")}{guide_extras.facts(app, words["from"])}{guide_extras.points(app, "questions", words["questions"])}
<section class="also"><h2>{words["others"]}</h2><ul>{related}</ul></section>
</main>""" + site_footer(tool.language)
    write(output, path, page, changed_on(*SOURCES[tool.repo], image.lstrip("/")), images=[image] if app.get("generated") else ())


def make_files(output):
    """The sitemap, the page for wrong addresses, and what is copied as it is."""
    shutil.copytree(ROOT / "assets", output / "assets", dirs_exist_ok=True)
    shutil.copytree(ROOT / "static", output, dirs_exist_ok=True)

    entries = []
    for path, changed, alternates, images in PAGES:
        links = "".join(f'<xhtml:link rel="alternate" hreflang="{code}" href="{absolute(other)}"/>' for code, other in alternates)
        links += "".join(f"<image:image><image:loc>{absolute(place)}</image:loc></image:image>" for place in images)
        entries.append(f"<url><loc>{BASE}/{path}</loc><lastmod>{changed}</lastmod>{links}</url>")
    # This repository does not know when another project's page last changed.
    for path in catalog.STANDALONE_PAGES.values():
        entries.append(f"<url><loc>{BASE}{html.escape(path)}</loc></url>")
    (output / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        + "\n".join(entries) + "\n</urlset>\n", encoding="utf-8", newline="\n")

    (output / "404.html").write_text("""<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>This page does not exist</title>
<meta name="robots" content="noindex"><link rel="stylesheet" href="/assets/home.css"></head>
<body><header class="wrap"><p class="who"><a href="/">tiadiff</a></p><h1>This page does not exist</h1>
<p class="lead">Maybe you were looking for <a href="/librecodec/">LibreCodec</a>, <a href="/">the software catalog</a> or the <a lang="it" href="/calcolo-tasse-rider/">calcolatore per i rider</a>.</p></header></body>
</html>
""", encoding="utf-8", newline="\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--output", type=Path, default=ROOT / "_site")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--offline", action="store_true")
    mode.add_argument("--require-release", action="store_true", help="fail instead of publishing an offline snapshot")
    options = parser.parse_args()

    release = find_release(options.offline, required=options.require_release)
    output = options.output.resolve()
    shutil.rmtree(output, ignore_errors=True)
    output.mkdir(parents=True)
    make_home(output, release)
    make_catalog_data(output, release)
    make_librecodec(output, release)
    head_commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True)
    manifest = {**release, "revision": head_commit.stdout.strip()}
    (output / "librecodec/release.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
    make_rider(output)
    make_files(output)
    print(f"{len(PAGES)} pages in {output}, LibreCodec {release['version']}")


if __name__ == "__main__":
    main()
