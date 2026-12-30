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
    heading = html.escape(labels["h1"]).replace("? ", "?<br>", 1)
    return FORMAT_CHECK, f"""
<div class="words"><p class="brand"><img src="{(ROOT / 'assets/librecodec.svg').as_uri()}">LibreCodec</p>
<h1>{heading}</h1><p class="promise">{html.escape(labels['private'])}</p></div>
<div class="samples">{samples}</div>"""


def librecodec(code):
    texts = import_module(f"content.librecodec_{code}")
    files = "".join(
        f'<div class="file"><svg viewBox="0 0 160 120">{picture}</svg><p class="name">{name}</p><p class="state">{after}</p></div>'
        for picture, (name, _, _, after) in list(zip(PICTURES, texts.HOME["demo"], strict=True))[:4])
    return LIBRECODEC, f"""
<div class="words"><p class="brand"><img src="{(ROOT / "assets/librecodec.svg").as_uri()}">LibreCodec</p>
<h1>{html.escape(texts.HOME["h1"])}</h1><p class="promise">{PROMISE[code]}</p></div>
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


def take(name, style, body, browser, folder):
    page = Path(folder) / f"{name}.html"
    page.write_text(f'<!doctype html><meta charset="utf-8"><style>{BASIC}{style}</style><body>{body}</body>', encoding="utf-8")
    target = ROOT / "assets/og" / f"{name}.png"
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
    browser = next((path for path in BROWSERS if path and Path(path).exists()), None)
    if not browser:
        sys.exit("Chrome was not found. Write its path in the variable CHROME.")
    makers = {f"librecodec-{code}": (lambda code=code: librecodec(code)) for code in LANGUAGES} | {"rider": rider, "home": home}
    makers.update({f"format-check-{code}": (lambda code=code: format_image(code)) for code in LANGUAGES})
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        for name in sys.argv[1:] or makers:
            style, body = makers[name]()
            take(name, style, body, browser, folder)


if __name__ == "__main__":
    main()
