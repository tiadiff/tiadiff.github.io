"""Markup for the local image and video format check. No upload form or third-party resources."""

import json
from html import escape

SITE_REPO = "https://github.com/tiadiff/tiadiff.github.io"
SOURCE = SITE_REPO + "/blob/main/assets/format-check.js"
POLICY = ("default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; "
          "connect-src 'none'; form-action 'none'; object-src 'none'; base-uri 'none'")

SEARCH = '<circle cx="10" cy="10" r="6.7"/><path d="m15 15 6 6"/>'
FOLDER = '<path d="M3 18V5a1 1 0 0 1 1-1h5l2 3h8a1 1 0 0 1 1 1v3M3 19l3-8h16l-3 8H3z"/>'
LOCK = '<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3M12 14v3"/>'


# The second row compares a video container with the codec declared by its first track.
EXAMPLES = (
    ("HEIC", "HEIC", ""), ("JPEG", "JPEG", ""), ("JXL", "JPEG XL", ""),
    ("MOV", "MOV", "HEVC"), ("MP4", "MP4", "H.264"), ("AV1", "MP4", "AV1"),
)


def example_button(name, label, codec):
    detail = f" <span>{codec}</span>" if codec else ""
    pressed = "true" if name == "HEIC" else "false"
    return f'<button type="button" data-example="{name}" aria-pressed="{pressed}">{label}{detail}</button>'


def icon(shape):
    return ('<svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" aria-hidden="true" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{shape}</svg>')


def body(codec, photo, film):
    t = codec.module.CHECK
    common = codec.common
    labels = {key: t[key] for key in ("demo", "actual", "advice", "unknown", "unreadable", "single", "busy")}
    translations = escape(json.dumps(labels, ensure_ascii=False))
    examples = "".join(example_button(*example) for example in EXAMPLES)
    steps = "".join(
        f'<a data-next="{key}" href="/{codec.path(key)}"{"" if key == "heic" else " hidden"}>{codec.page(key)["nav"]} '
        '<span aria-hidden="true">→</span></a>' for key in ["heic", "jxl", "hevc", "av1", "sound"])
    related = "".join(
        f'<li><a href="/{codec.path(key)}">{codec.page(key)["h1"]}</a></li>'
        for key in ["heic", "jxl", "hevc", "av1", "sound", "home"])
    return f"""
<main id="main" class="file-check" data-labels="{translations}">
<section class="scanner wrap" aria-labelledby="check-title">
<div class="instructions">
<p class="reader-label">{icon(SEARCH)}{escape(t['nav'])}</p>
<h1 id="check-title">{escape(t['h1'])}</h1>
<p class="lead">{escape(t['lead'])}</p>
<div class="drop-area" id="drop-area" hidden>
<label class="button browse">{icon(FOLDER)}{escape(t['select'])}
<input type="file" id="local-file" aria-label="{escape(t['select'])}" aria-describedby="file-privacy"></label>
<span>{escape(t['drop'])}</span></div>
<p class="note" id="fallback">{escape(t['noscript'])}</p>
<p id="file-privacy">{icon(LOCK)}<span>{escape(t['private'])}</span></p>
</div>
<div class="check-panel">
<div class="check-head"><span id="mode">{escape(t['demo'])}</span>
<button id="reset-check" type="button" hidden>{escape(t['reset'])}</button></div>
<div id="finding" data-origin="example" role="status" aria-live="polite" aria-atomic="true" data-kind="heic">
<div class="file-detail"><div class="cover" aria-hidden="true">
<svg viewBox="0 0 100 86" class="selected-file" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round">
<path d="M30 10h27l16 16v49H28V10zM57 10v17h16"/>
<g class="image-mark"><path d="M36 39h28v24H36zM36 58l9-9 10 10 4-4 5 5"/><circle cx="56" cy="46" r="2.3"/></g>
<path class="video-mark" d="M43 39v24l19-12z"/>
</svg>
<svg viewBox="0 0 160 120" class="photo-art">{photo}</svg>
<svg viewBox="0 0 160 120" class="movie-art">{film}</svg>
</div>
<div class="result-copy"><h2 id="file-format">HEIC</h2>
<dl><div id="codec-row"><dt>{escape(t['codec'])}</dt><dd id="encoding">HEVC (H.265)</dd></div>
<div id="tag-row"><dt>{escape(t['tag'])}</dt><dd><code id="tag">ftyp · heic</code></dd></div></dl></div></div>
<p id="reading">{escape(t['advice']['heic'])}</p>
<div class="next-step">{steps}</div></div>
<div id="examples" role="group" aria-label="{escape(t['examples'])}" hidden>
<p>{escape(t['examples'])}</p><div class="sample-list">{examples}</div></div>
</div>
</section>
<section class="file-types"><div class="wrap">
<div><h2>{escape(t['photo'])}</h2><p>HEIC, HEIF, AVIF, JPEG, PNG, WebP, GIF, JPEG XL</p></div>
<div><h2>{escape(t['video'])}</h2><p>MP4, MOV · HEVC (H.265), H.264, AV1, VP9, ProRes</p></div>
</div></section>
<div class="wrap section help-columns">
<section><h2>{common['questions']}</h2><div class="questions">{codec.questions(t['faq'])}</div></section>
<div><section><h2>{common['guides']}</h2><ul class="more">{related}</ul></section>
<div class="sources"><p>{common['sources']}</p><ul>
<li><a href="https://mp4ra.org/registered-types/brands" lang="en">MP4 Registration Authority · Brands</a></li>
<li><a href="https://mp4ra.org/registered-types/codecs" lang="en">MP4 Registration Authority · Codecs</a></li>
<li><a href="https://www.loc.gov/preservation/digital/formats/fdd/fdd000526.shtml" lang="en">Library of Congress · HEIC/HEIX</a></li>
</ul></div></div></div></main>"""
