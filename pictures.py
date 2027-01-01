"""Makes the pictures that social networks and chats show beside a link, in assets/og.

    python pictures.py                 makes all of them
    python pictures.py librecodec-it   makes one

It needs Pillow (pip install pillow) and Chrome, Edge or Chromium. Run it again after changing a title: the pictures
are kept in the repository, so that the site can be made without them.
"""

import html
import os
import shutil
import subprocess
import sys
import tempfile
from importlib import import_module
from pathlib import Path

from PIL import Image

from build import LANGUAGES, PICTURES, ROOT
from content import handbook

BROWSERS = [
    os.environ.get("CHROME", ""),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    shutil.which("google-chrome") or "",
    shutil.which("chromium") or "",
]

PROMISE = {
    "en": "Free and open source, for Windows 11 and 10",
    "it": "Gratis e open source, per Windows 11 e 10",
    "de": "Kostenlos und quelloffen, für Windows 11 und 10",
    "es": "Gratis y de código abierto, para Windows 11 y 10",
    "fr": "Gratuit et open source, pour Windows 11 et 10",
    "pt": "Grátis e de código aberto, para Windows 11 e 10",
    "ja": "Windows 11・10 対応、無料のオープンソースソフトウェア",
    "pl": "Bezpłatny program z otwartym kodem dla Windows 11 i 10",
    "ko": "Windows 11 및 10용 무료 오픈 소스 프로그램",
    "nl": "Gratis en open source voor Windows 11 en 10",
}

BASIC = """
* { box-sizing: border-box; margin: 0; }
body { width: 1280px; height: 640px; overflow: hidden; font-family: "Segoe UI Variable Display", "Segoe UI", system-ui, sans-serif; }
"""

LIBRECODEC = """
body { background: #123c78; color: #fff; display: grid; grid-template-columns: 1fr 552px; }
.words { padding: 62px 40px 56px 68px; display: flex; flex-direction: column; }
.brand { display: flex; align-items: center; gap: 18px; font-size: 34px; font-weight: 700; }
.brand img { width: 62px; height: 62px; }
h1 { font-size: 58px; line-height: 1.12; letter-spacing: -.022em; font-weight: 680; margin: auto 0; text-wrap: balance; }
.promise { font-size: 27px; line-height: 1.35; color: #cfe3ff; text-wrap: balance; }
.files { background: #eaf2f4; padding: 44px 40px; display: grid; grid-template-columns: 1fr 1fr; gap: 22px 28px; align-content: center; color: #0f2430; }
.file { text-align: center; }
.file svg { display: block; width: 100%; border-radius: 10px; }
.name { font-size: 20px; font-weight: 650; margin-top: 8px; line-height: 1.25; }
.state { font-size: 19px; font-weight: 650; color: #0a725d; line-height: 1.25; }
"""

RIDER = """
body { background: #1b2124; color: #edf1ee; display: grid; grid-template-columns: 1fr 520px; align-items: center; gap: 56px; padding: 0 64px; }
h1 { font-size: 74px; line-height: 1.04; letter-spacing: -.03em; font-weight: 800; text-wrap: balance; margin-bottom: 28px; }
.lead { font-size: 30px; line-height: 1.4; color: #b9c4c5; text-wrap: balance; }
.card { background: #cdf23c; color: #1b2124; border-radius: 26px; padding: 34px 38px 38px; }
.card p { font-size: 26px; font-weight: 650; }
.big { font-size: 92px !important; font-weight: 850 !important; letter-spacing: -.04em; line-height: 1.12; }
.strip { display: flex; gap: 4px; height: 34px; border-radius: 10px; overflow: hidden; margin: 22px 0 20px; }
.rows { display: grid; gap: 8px; font-size: 24px; font-weight: 600; }
.rows div { display: flex; align-items: center; gap: 14px; }
.rows i { width: 20px; height: 20px; border-radius: 5px; }
.rows b { margin-left: auto; font-variant-numeric: tabular-nums; }
"""

HOME = """
body { background: #eef2f4; color: #13212a; display: grid; grid-template-columns: 1fr 470px; align-items: center; gap: 48px; padding: 0 70px; }
.who { font-size: 32px; font-weight: 700; margin-bottom: 26px; color: #17488f; }
h1 { font-size: 74px; line-height: 1.06; letter-spacing: -.03em; font-weight: 720; text-wrap: balance; }
ul { list-style: none; padding: 0; font-size: 28px; font-weight: 600; }
li { padding: 13px 0; border-top: 2px solid #c6d2d8; }
li:last-child { border-bottom: 2px solid #c6d2d8; }
"""


FORMAT_CHECK = """
body { background: #103154; color: #fff; display: grid; grid-template-columns: 57% 43%; }
.words { padding: 60px 44px 60px 68px; display: flex; flex-direction: column; }
.brand { display: flex; align-items: center; gap: 15px; font-size: 33px; font-weight: 700; }
.brand img { width: 60px; height: 60px; }
h1 { font-size: 69px; line-height: 1.13; font-weight: 720; letter-spacing: -.04em; margin: auto 0; }
.promise { color: #a3efcf; font-size: 28px; line-height: 1.36; font-weight: 570; text-wrap: pretty; }
.samples { background: #e6f3f4; color: #103154; padding: 55px 48px; display: grid; gap: 24px; align-content: center; }
.sample { display: flex; align-items: center; gap: 28px; padding: 29px 26px; border-radius: 24px; background: #fff; }
.sample svg { width: 162px; border-radius: 14px; }
.sample span { font-size: 21px; color: #0a725d; font-weight: 650; }
.sample h2 { font-weight: 750; font-size: 47px; line-height: 1.14; letter-spacing: -.03em; margin: 5px 0; }
.sample p { color: #425d6c; font-size: 24px; font-weight: 550; }
"""


def format_image(code):
    labels = import_module(f"content.librecodec_{code}").CHECK
    samples = "".join(
        f'<div class="sample"><svg viewBox="0 0 160 120">{PICTURES[number]}</svg>'
        f'<div><span>{html.escape(labels["demo"])}</span><h2>{kind}</h2><p>{codec}</p></div></div>'
        for number, (kind, codec) in enumerate([("HEIC", "HEVC (H.265)"), ("MP4", "H.264 (AVC)")]))
    heading = html.escape(labels["h1"]).replace("? ", "?<br>", 1).replace("？ ", "？<br>", 1)
    privacy = html.escape(labels["private"])
    if code == "ja":
        privacy = privacy.replace("。", "。<br>", 1)
    elif code == "ko":
        privacy = privacy.replace(". ", ".<br>", 1)
    return FORMAT_CHECK, f"""
<div class="words"><p class="brand"><img src="{(ROOT / 'assets/librecodec.svg').as_uri()}">LibreCodec</p>
<h1>{heading}</h1><p class="promise">{privacy}</p></div>
<div class="samples">{samples}</div>"""


def librecodec(code):
    texts = import_module(f"content.librecodec_{code}")
    files = "".join(
        f'<div class="file"><svg viewBox="0 0 160 120">{picture}</svg><p class="name">{name}</p><p class="state">{after}</p></div>'
        for picture, (name, _, _, after) in list(zip(PICTURES, texts.HOME["demo"], strict=True))[:4])
    headline = html.escape(texts.HOME["h1"])
    if code == "ja":
        headline = headline.replace(" HEVC", "<br>HEVC", 1)
    return LIBRECODEC, f"""
<div class="words"><p class="brand"><img src="{(ROOT / "assets/librecodec.svg").as_uri()}">LibreCodec</p>
<h1>{headline}</h1><p class="promise">{PROMISE[code]}</p></div>
<div class="files">{files}</div>"""


def rider():
    texts = import_module("content.rider")
    gross, fuel = 1400, 1100 / 35 * 1.75
    income = gross * texts.PROFIT
    inps = income * texts.INPS_FULL
    tax = (income - inps) * texts.TAX_START
    parts = [("#6f9400", "Netto", gross - fuel - inps - tax), ("#e07a2f", "Carburante", fuel), ("#3f6fb5", "INPS", inps), ("#8a4fa8", "Imposta", tax)]
    strip = "".join(f'<i style="background:{colour};flex:{value}"></i>' for colour, _, value in parts)
    rows = "".join(f'<div><i style="background:{colour}"></i>{name}<b>{value:.0f} €</b></div>' for colour, name, value in parts[1:])
    return RIDER, f"""
<div><h1>Rider: quanto ti resta in tasca?</h1><p class="lead">Calcolatore gratuito per partita IVA e prestazione occasionale</p></div>
<div class="card"><p>Su 1.400 euro ti restano</p><p class="big">{parts[0][2]:,.0f} €</p><div class="strip">{strip}</div><div class="rows">{rows}</div></div>
""".replace(f"{parts[0][2]:,.0f} €", f"{parts[0][2]:,.0f} €".replace(",", "."))


def home():
    texts = import_module("content.home")
    names = ["HEVC and HEIC codecs for Windows", "A form filler for any PDF", "A dungeon shooter and its engine", "Tools for the SparkX i7 printer", "Emulators and Mac apps"]
    return HOME, f'<div><p class="who">tiadiff</p><h1>{texts.H1}</h1></div><ul>{"".join(f"<li>{name}</li>" for name in names)}</ul>'


GUIDE_LABELS = {
    "hevc": ("HEVC", "H.265 · MP4 · MOV"),
    "heic": ("HEIC", "HEIF · iPhone"),
    "sound": ("MKV", "DTS · AC-3 · E-AC-3"),
    "jxl": ("JPEG XL", "JXL"),
    "av1": ("AV1", "MP4 · MKV · WebM"),
    "raw": ("RAW", "CR3 · NEF · ARW · RAF"),
    "proraw": ("Apple<br>ProRAW", "iPhone · DNG"),
    "camera": ("CR3 · NEF<br>ARW", "Canon · Nikon · Sony"),
    "office": ("Office", "DOCX · XLSX · PPTX"),
    "cad": ("CAD + 3D", "STEP · STL · 3MF"),
    "midi": ("MIDI", "KAR · MID · RMI"),
    "av2": ("AV2", "MP4 · MKV · WebM"),
}

GUIDE_STYLE = """
body { background: #113551; color: white; display: grid; grid-template-columns: 618px 662px; }
.intro { display: grid; grid-template-rows: 64px 1fr 36px; padding: 61px 24px 54px 66px; }
.brand { display: flex; align-items: center; gap: 16px; font-size: 35px; font-weight: 700; }
.brand img { width: 62px; height: 62px; }
.topic { align-self: center; }
h1 { font-size: 108px; font-weight: 750; line-height: 1.02; letter-spacing: -.045em; }
.formats { color: #8cf0d6; font-size: 38px; font-weight: 600; margin-top: 24px; }
.platform { font-size: 26px; color: #c7deef; }
.example { background: #e7f1f3; color: #123551; display: grid; align-content: center; justify-items: center; }
.panel { width: 568px; border-radius: 22px; box-shadow: 0 8px 27px #12355123; background: white; overflow: hidden; }
.panel img { display: block; width: 100%; }
.cut { overflow: hidden; position: relative; margin: auto; }
.cut img { max-width: none; position: absolute; }
.arrow { text-align: center; font-size: 52px; line-height: 76px; font-weight: 600; color: #0a725d; }
.document { padding: 32px; font-size: 25px; }
.document caption { margin-bottom: 24px; font-size: 30px; font-weight: 700; text-align: left; }
table { border-collapse: collapse; font-size: 21px; width: 100%; }
th, td { text-align: left; padding: 14px 10px; border: 1px solid #cddce3; white-space: nowrap; }
thead { background: #096957; color: white; }
tbody tr:nth-child(even) { background: #edf5f4; }
.clip { background: #164b77; color: white; padding: 28px 34px; font-size: 29px; text-align: center; }
.clip svg { display: block; margin: 24px auto 20px; width: 320px; height: 180px; }
.clip b { color: #8cf0d6; }
.file-card { width: 430px; }
.file-card svg { display: block; width: 100%; }
.file-card p { padding: 24px; text-align: center; font-weight: 600; font-size: 32px; }
.sound-card h2 { font-size: 37px; margin-bottom: 22px; }
.sound-card p { font-size: 24px; padding: 19px 0; border-top: 1px solid #b1ced6; }
.sound-card b { color: #096957; display: inline-block; width: 125px; }
"""


def file_guide(key):
    """Language-neutral links: crops of the same gallery images and the same data as the article."""
    title, formats = GUIDE_LABELS[key]

    def photo(number, crop=None):
        filename, width, _ = handbook.PHOTOS[number]
        url = (ROOT / "content/examples" / filename).as_uri()
        if crop is None:
            return f'<div class="panel"><img src="{url}"></div>'
        x, y, w, h = crop
        return (f'<div class="panel" style="width:{w}px"><div class="cut" style="width:{w}px;height:{h}px">'
                f'<img src="{url}" style="width:{width}px;left:-{x}px;top:-{y}px"></div></div>')

    if key in ("hevc", "heic", "jxl", "av1"):
        number = {"heic": 0, "hevc": 1, "av1": 2, "jxl": 4}[key]
        name = "film.webm" if key == "av1" else import_module("content.librecodec_en").HOME["demo"][number][0]
        content = (f'<div class="panel file-card"><svg viewBox="0 0 160 120">{PICTURES[number]}</svg>'
                   f'<p>{html.escape(name)}</p></div>')
    elif key == "sound":
        content = """<div class="panel document sound-card"><h2>film.mkv</h2>
<p><b>AC-3</b> Dolby Digital</p><p><b>E-AC-3</b> Dolby Digital Plus</p><p><b>DTS</b> DTS-HD</p></div>"""
    elif key == "raw":
        content = photo(1, (228, 158, 568, 421))
    elif key == "camera":
        content = photo(7, (296, 209, 594, 203)) + '<div class="arrow">↓</div>' + photo(8, (296, 209, 594, 162))
    elif key == "proraw":
        content = photo(8, (296, 209, 594, 357))
    elif key == "office":
        content = f'<div class="panel document">{handbook.SHEET}</div>'
    elif key == "av2":
        content = """<div class="panel clip">av2-main10.mp4
<svg viewBox="0 0 320 180"><rect x="2" y="2" width="316" height="176" rx="16" fill="#113551" stroke="#8cf0d6" stroke-width="4"/>
<path d="M136 51 L203 90 L136 129Z" fill="#8cf0d6"/></svg><b>320 × 180</b> · 30 fps</div>"""
    else:
        content = photo(handbook.MEDIA[key][0])
    platform = "Windows 11 · 10" if key in ("jxl", "av1") else "Windows 11"
    return GUIDE_STYLE, f"""
<div class="intro"><p class="brand"><img src="{(ROOT / 'assets/librecodec.svg').as_uri()}">LibreCodec</p>
<div class="topic"><h1>{title}</h1><p class="formats">{formats}</p></div>
<p class="platform">{platform}</p></div><div class="example">{content}</div>"""


PROJECT = """
body { background: #103044; color: #fff; display: grid; grid-template-columns: minmax(0, 1fr) 600px; }
body.alone { grid-template-columns: minmax(0, 1fr); }
.words { padding: 58px 46px 54px 66px; display: flex; flex-direction: column; min-width: 0; }
.brand { display: flex; align-items: center; gap: 15px; font-size: 31px; font-weight: 700; color: #d6ebf2; }
.brand img { width: 50px; height: 50px; }
h1 { font-size: 66px; line-height: 1.06; letter-spacing: -.035em; font-weight: 800; margin-top: auto; text-wrap: balance; overflow-wrap: break-word; }
h1.long { font-size: 52px; }
.subtitle { font-size: 31px; line-height: 1.32; color: #d6ebf2; margin: 22px 0 auto; text-wrap: pretty; }
.platform { font-size: 25px; font-weight: 600; color: #95f5cf; }
.shot { background: #e7f1f3; display: grid; place-items: center; padding: 40px; min-width: 0; }
.shot img { max-width: 520px; max-height: 556px; border-radius: 14px; box-shadow: 0 10px 30px #10304440; }
.alone h1 { font-size: 92px; max-width: 1080px; }
.alone .subtitle { font-size: 40px; max-width: 1000px; }
"""


def project(tool, guide, picture=None):
    """The cover of a project found by sync.py. Without a picture in its README, the words take all the space."""
    name = html.escape(tool["name"])
    shot = f'<div class="shot"><img src="{Path(picture).resolve().as_uri()}"></div>' if picture else ""
    script = "" if picture else "<script>document.body.className='alone'</script>"
    return PROJECT, f"""
<div class="words"><p class="brand"><img src="{(ROOT / 'assets/tiadiff.svg').as_uri()}">tiadiff</p>
<h1{' class="long"' if len(tool["name"]) > 24 else ""}>{name}</h1><p class="subtitle">{html.escape(guide["subtitle"])}</p>
<p class="platform">{html.escape(tool["platform"])}</p></div>{shot}{script}"""


def find_browser():
    return next((path for path in BROWSERS if path and Path(path).exists()), None)


def markup(name, style, body):
    code = name.rpartition("-")[2]
    lang = code if code in LANGUAGES else ("it" if name == "rider" else "en")
    if lang in ("ja", "ko"):
        style += "h1 { font-size: 49px; line-height: 1.28; letter-spacing: 0; word-break: keep-all; }"
        if lang == "ja":
            style += "h1 { font-size: 45px; word-break: normal; line-break: strict; }"
    return f'<!doctype html><html lang="{lang}"><meta charset="utf-8"><style>{BASIC}{style}</style><body>{body}</body></html>'


def take(name, style, body, browser, folder):
    page = Path(folder) / f"{name}.html"
    page.write_text(markup(name, style, body), encoding="utf-8")
    pending = name.startswith("guide-") and name.removeprefix("guide-") in handbook.RELATED
    location = "content/examples/og" if pending else "assets/og"
    target = ROOT / location / f"{name}.png"
    target.parent.mkdir(parents=True, exist_ok=True)
    # The window has a frame, even when it is not shown: it is larger than the picture, which is cut out of it.
    subprocess.run(
        [browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--allow-file-access-from-files",
         f"--user-data-dir={folder}/profile", "--window-size=1500,900", f"--screenshot={target}", page.as_uri()],
        check=True, capture_output=True, timeout=60)
    with Image.open(target) as picture:
        cut = picture.convert("RGB").crop((0, 0, 1280, 640))
    cut.quantize(colors=256, dither=Image.Dither.NONE).save(target, optimize=True)
    print(target)


def main():
    browser = find_browser()
    if not browser:
        sys.exit("Chrome was not found. Write its path in the variable CHROME.")
    makers = {f"librecodec-{code}": (lambda code=code: librecodec(code)) for code in LANGUAGES} | {"rider": rider, "home": home}
    makers.update({f"format-check-{code}": (lambda code=code: format_image(code)) for code in LANGUAGES})
    makers.update({f"guide-{key}": (lambda key=key: file_guide(key)) for key in GUIDE_LABELS})
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        for name in sys.argv[1:] or makers:
            style, body = makers[name]()
            take(name, style, body, browser, folder)


if __name__ == "__main__":
    main()
