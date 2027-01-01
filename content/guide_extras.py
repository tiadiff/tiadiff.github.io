"""Optional, local previews for the setup guides. The text and links work without scripts."""

from html import escape

from content import format_check

# Transcribed from Fast-SystemEqualizer v1.0.1, MainWindow.xaml.cs, not EQ recommendations.
BANDS = [32, 64, 125, 250, 500, 1000, 2000, 4000, 8000, 16000]
PRESETS = {
    'Acoustic': [5, 4, 3, 1, 1, 1, 3, 4, 3, 2],
    'Bass Booster': [8, 6, 4, 2, 0, 0, 0, 0, 0, 0],
    'Classical': [5, 4, 3, 2, -1, -1, 0, 3, 4, 5],
    'Electronic': [6, 5, 2, 0, -2, 1, 1, 2, 5, 6],
    'Hip-Hop': [6, 5, 2, 3, -1, -1, 1, -1, 2, 3],
    'Jazz': [5, 3, 1, 2, -1, -1, 0, 2, 3, 4],
    'Pop': [-1, 2, 4, 5, 3, 0, -1, -1, 2, 1],
    'Rock': [6, 4, 2, -1, -2, -1, 1, 3, 5, 6],
    'Spoken Word': [-4, -1, 0, 2, 5, 5, 4, 2, -1, -4],
    'Treble Booster': [0, 0, 0, 0, 0, 1, 3, 5, 7, 8],
}

GBZ_CONTROLS = [
    ("Move", "D-pad or left stick"),
    ("A", "A"),
    ("B", "B or X"),
    ("Start", "Menu (Start)"),
    ("Select", "View (Back)"),
]

DOTNET = "https://dotnet.microsoft.com/en-us/download/dotnet/"
REQUIREMENTS = {
    "gbz": [(".NET 10 for Windows", DOTNET + "10.0")],
    "easy-video-trimmer": [(".NET 8 for Windows", DOTNET + "8.0"),
                          ("Library licence", "https://ffmpeg.xabe.net/license.html")],
    "fast-system-equalizer": [("Equalizer APO", "https://sourceforge.net/projects/equalizerapo/"),
                              (".NET 10 for Windows", DOTNET + "10.0")],
}


SCRIPTS = {
    "easy-video-trimmer": ["guide-tools.js"],
    "fast-system-equalizer": ["guide-tools.js"],
    "browser-fingerprint": ["fingerprint.js"],
}

# The test reads the device: the page cannot connect to anything, so what it reads stays there.
POLICIES = {"browser-fingerprint": format_check.POLICY}


def own(app):
    """The name of the guide with a preview, or nothing for the guides drafted from a README."""
    return "" if app.get("generated") else app["slug"]


def shortcut(slug):
    labels = {"easy-video-trimmer": "Clip length example", "fast-system-equalizer": "Compare all presets",
              "gbz": "Xbox controller map", "browser-fingerprint": "Try the test"}
    if slug not in labels:
        return ""
    return f'<a class="jump-to-demo" href="#guide-preview">{labels[slug]} ↓</a>'


def required(app):
    return REQUIREMENTS.get(own(app)) or app.get("requirements", [])


def requirements(app):
    if not required(app):
        return ""
    links = "".join(f'<a href="{escape(url)}">{escape(title)}</a>' for title, url in required(app))
    return f'<nav class="dependencies" aria-label="Requirements and licences">{links}</nav>'


def commands(text):
    return f'<pre tabindex="0"><code>{escape(text)}</code></pre>'


def table(name, head, rows):
    """Rows with a heading of their own. The first column of the head can be empty."""
    titles = "".join(f'<th scope="col">{escape(title)}</th>' if title else "<td></td>" for title in head)
    lines = "".join(
        f'<tr><th scope="row">{escape(first)}</th>' + "".join(f"<td>{escape(cell)}</td>" for cell in cells) + "</tr>"
        for first, *cells in rows)
    top = f"<thead><tr>{titles}</tr></thead>" if head else ""
    return f'<table class="facts-table" aria-labelledby="{name}">{top}<tbody>{lines}</tbody></table>'


def facts(app, label, name="facts"):
    """The part of a guide that is different for each project, as a table."""
    content = app.get(name)
    if not content:
        return ""
    lead, text = (f"<p>{escape(content[part])}</p>" if part in content else "" for part in ("lead", "text"))
    source = ""
    if "source" in content:
        title, url = content["source"]
        source = f'<p class="from">{escape(label)} <a href="{escape(url)}">{escape(title)}</a></p>'
    return (f'<section class="facts"><h2 id="{name}">{escape(content["title"])}</h2>{lead}'
            f'{table(name, content.get("head", ()), content["rows"])}{text}{source}</section>')


def points(app, name, title):
    """Features, or questions with their answers, as they are in the README of the project."""
    items = "".join(f"<li>{f'<h3>{escape(head)}</h3>' if head else ''}<p>{escape(text)}</p></li>" for head, text in app.get(name, []))
    return f'<section class="facts"><h2 id="{name}">{escape(title)}</h2><ul class="points">{items}</ul></section>' if items else ""


def fingerprint():
    """The test of PrivacyPrint Inspector, without React. It reads nothing before the button is pressed."""
    return """<div id="fingerprint" hidden>
<h2>What this browser tells</h2>
<button type="button" class="button" id="show-id">Show my ID</button>
<div id="reading" hidden aria-live="polite">
<p class="id-start"><span>Your ID begins with</span> <b id="short-id"></b></p>
<dl class="controller" id="signals"></dl>
<p class="whole-id"><code id="whole-id"></code></p></div></div>
<noscript><p>The test needs JavaScript.</p></noscript>"""


def clip_clock():
    return """<div id="clip-clock" hidden>
<h2>Plan your cut</h2>
<p id="clip-help">Enter two times as HH:MM:SS. No video is uploaded.</p>
<div class="time-fields">
<label>Inizio · Start<input type="text" id="clip-in" value="00:00:12" maxlength="8" aria-describedby="clip-help" autocomplete="off" spellcheck="false"></label>
<label>Fine · End<input type="text" id="clip-out" value="00:00:41" maxlength="8" aria-describedby="clip-help" autocomplete="off" spellcheck="false"></label>
</div>
<div class="timeline" aria-hidden="true"><span></span></div>
<div class="result"><output id="clip-result" for="clip-in clip-out" aria-live="polite"></output>
<button type="button" id="example">Use example</button></div></div>"""


def equalizer():
    # Read the graph from this same table so that JS and the accessible version cannot diverge.
    header = "".join(f'<th scope="col">{freq}</th>' for freq in BANDS)
    rows = "".join(
        f'<tr><th scope="row">{escape(name)}</th>' + "".join(f'<td>{gain}</td>' for gain in values) + '</tr>'
        for name, values in PRESETS.items())
    return f"""<div id="preset-view" hidden>
<div class="meter-heading"><label for="preset">Preview a preset</label><select id="preset"></select></div>
<div class="meter" aria-hidden="true"><div class="meter-scale"><span>Gain · dB</span><span>Frequency · Hz</span></div>
<div class="bands"></div></div>
<p class="sr" id="gain-readout" aria-live="polite"></p>
<p class="preview-note">This preview only shows the curve. It does not change your sound.</p>
</div>
<details class="settings"><summary>All 10 presets in numbers</summary>
<div role="region" aria-label="Equalizer preset values" tabindex="0" class="scroll-gains">
<table id="gains"><caption>Gain in dB at each frequency in Hz</caption>
<thead><tr><th scope="col">Preset</th>{header}</tr></thead><tbody>{rows}</tbody></table></div></details>"""


def controls():
    buttons = "".join(f'<div><dt>{escape(action)}</dt><dd>{escape(key)}</dd></div>' for action,key in GBZ_CONTROLS)
    return f'<h2>Xbox controller map</h2><dl class="controller">{buttons}</dl>'


def media(app, image):
    slug = own(app)
    if slug == "browser-fingerprint":
        return f'<figure id="guide-preview" class="mini-guide">{fingerprint()}<figcaption>{escape(app["caption"])}</figcaption></figure>'
    width, height = app["dimensions"]
    picture = f'<img src="{image}" width="{width}" height="{height}" alt="{escape(app["alt"])}">'
    caption = f'<figcaption>{escape(app["caption"])}</figcaption>'
    if slug == "fast-system-equalizer":
        return f'<figure id="guide-preview" class="mini-guide equalizer">{picture}{equalizer()}{caption}</figure>'
    if slug == "easy-video-trimmer":
        return f'<figure id="guide-preview" class="mini-guide cut-demo">{picture}{clip_clock()}{caption}</figure>'
    if slug == "gbz":
        return f'<figure id="guide-preview" class="mini-guide game-pad">{picture}{controls()}{caption}</figure>'
    return f'<figure>{picture}\n{caption}</figure>'
