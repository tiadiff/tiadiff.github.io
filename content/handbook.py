"""Format guides shipped only with the stable version that introduced the features."""

import html
import shutil
from pathlib import Path

from content.releases import PROJECT, REPO, parts

FIRST = (0, 16, 0)
GALLERY = f"https://tiadiff.github.io/{PROJECT.split('/')[1]}/"
# Project gallery, revision 536a87c3666edfc67ab5b10cd5ab40f187994d7d. Original WebP files, not mock-ups.
PHOTOS = {
    1: ("01-robot.webp", 1024, 768),
    7: ("07-raw-before.webp", 1024, 768),
    8: ("08-raw-explorer.webp", 1024, 768),
    29: ("29-kar-short.webp", 800, 632),
    56: ("56-parts.webp", 796, 596),
}
MEDIA = {"raw": (1,), "proraw": (8,), "camera": (7, 8), "cad": (56,), "midi": (29,)}
SAMPLES = f"{REPO}/blob/9e2eac3572e84cb1effc94015a4643ae667352e0/tests/media/"
LANG = {
    "en": "en-us", "it": "it-it", "de": "de-de", "es": "es-es", "fr": "fr-fr", "pt": "pt-br",
    "ja": "ja-jp", "pl": "pl-pl", "ko": "ko-kr", "nl": "nl-nl",
}
RELATED = {
    "raw": ("proraw", "camera", "heic"),
    "proraw": ("heic", "jxl", "raw", "camera"),
    "camera": ("raw", "proraw", "cad"),
    "office": ("cad", "camera"),
    "cad": ("office", "camera"),
    "midi": ("sound", "av2"),
    "av2": ("av1", "hevc", "sound", "midi"),
}
BADGES = {
    "raw": "RAW", "proraw": "DNG", "camera": "CR3 · NEF · ARW", "office": "DOCX · XLSX · PPTX",
    "cad": "STEP · STL · 3MF", "midi": "MID · KAR", "av2": "AV2",
}


def enabled(release):
    return parts(release["version"]) >= FIRST


def copy_examples(output):
    folder = Path(__file__).parent / "examples"
    target = output / "assets" / "examples"
    target.mkdir(parents=True, exist_ok=True)
    for filename, _, _ in PHOTOS.values():
        shutil.copyfile(folder / filename, target / filename)
    sharing = output / "assets/og"
    sharing.mkdir(parents=True, exist_ok=True)
    for key in RELATED:
        filename = f"guide-{key}.png"
        shutil.copyfile(folder / "og" / filename, sharing / filename)


def contents(codec):
    if not codec.extra:
        return ""
    cards = "".join(
        f'<li><a href="/{codec.path(key)}"><span>{BADGES[key]}</span>{item["h1"]}</a></li>'
        for key, item in codec.extra.items()
    )
    return (
        '<section class="section" id="file-guides"><div class="wrap">'
        f'<h2>{codec.module.WORKSHOP["index"]}</h2><ul class="file-guides">{cards}</ul></div></section>'
    )


def photo(number, alt):
    filename, width, height = PHOTOS[number]
    return (
        f'<a href="/assets/examples/{filename}"><img src="/assets/examples/{filename}" '
        f'width="{width}" height="{height}" alt="{html.escape(alt)}" decoding="async"></a>'
    )


# Cells A1:D4 of the project’s samples.xlsx, with the original Italian headings.
SHEET = """<table lang="it"><caption>samples.xlsx · A1:D4</caption>
<thead><tr><th scope="col">Sorgente</th><th scope="col">Durata</th><th scope="col">Canali</th><th scope="col">Frequenza</th></tr></thead>
<tbody><tr><th scope="row">Voce</th><td>30 s</td><td>1</td><td>48 kHz</td></tr>
<tr><th scope="row">Pianoforte</th><td>2 min</td><td>2</td><td>44,1 kHz</td></tr>
<tr><th scope="row">Orchestra</th><td>5 min</td><td>6</td><td>96 kHz</td></tr></tbody></table>"""


def example(key, article, labels):
    caption = html.escape(article["caption"])
    if key == "office":
        content = f'<div class="sample-table" tabindex="0" role="region" aria-label="samples.xlsx">{SHEET}</div>'
    elif key == "av2":
        # Stream dimensions and 30 frames from the project's av2-main10.mp4 reference output.
        content = (
            '<div class="stream-sample"><code>av2-main10.mp4</code>'
            '<div><span>MP4</span> <span aria-hidden="true">→</span> <b>AV2</b> '
            '<span aria-hidden="true">→</span> <span>320 × 180 · 30 fps</span></div></div>'
        )
    else:
        images = MEDIA[key]
        labels_for_images = labels["pair"] if key == "camera" else [article["alt"]]
        content = "".join(photo(i, alt) for i, alt in zip(images, labels_for_images, strict=True))
        if len(images) > 1:
            content = f'<div class="compare-raw">{content}</div>'
    return f'<figure class="file-example" id="file-example">{content}<figcaption>{caption}</figcaption></figure>'


def sources(code, key, labels):
    items = [("LibreCodec 0.16.0", REPO + "/releases/tag/v0.16.0")]
    if key in MEDIA:
        items.append((labels["gallery"], f"{GALLERY}#img-{MEDIA[key][0]:02d}"))
    if key in ("raw", "camera"):
        items.append(("Microsoft · Raw Image Extension", "https://apps.microsoft.com/detail/9nctdw2w1bh8"))
    if key == "proraw":
        items.append(("Apple · ProRAW", f"https://support.apple.com/{LANG[code]}/119916"))
    if key == "office":
        items.append(("samples.xlsx", SAMPLES + "previews/samples.xlsx"))
    if key == "av2":
        items.append(("av2-main10.mp4 · 320 × 180", SAMPLES + "av2-main10.mp4.framemd5"))
    return items


def guides(module, release):
    if not enabled(release):
        return {}
    labels = module.WORKSHOP
    result = {}
    for key in RELATED:
        article = labels["articles"][key]
        steps = "".join(f"<li>{html.escape(step)}</li>" for step in article["steps"])
        body = (
            f'<p class="file-requirement">{labels["version"]} · '
            f'<a href="{{home}}#install">{module.HOME["install_title"]}</a></p>'
            f'<h2>{labels["how"]}</h2><ol class="file-steps">{steps}</ol>'
            + example(key, article, labels) + "{download}"
        )
        result[key] = {
            "slug": article["slug"], "nav": article["nav"],
            "title": article["title"], "h1": article["title"],
            "description": article["description"], "answer": html.escape(article["answer"]),
            "body": body, "faq": [(article["question"], html.escape(article["reply"]))],
            "sources": sources(module.LANGUAGE["code"], key, labels),
        }
    return result
