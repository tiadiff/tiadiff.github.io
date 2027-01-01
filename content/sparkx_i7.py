"""Hub of the tools for the Creality SPARKX i7, and a way into the community list.

The figures come from the pages in SOURCES and from the README of the list. The names of the sections are its headings.
"""
from html import escape

from content import auto
from content.home import AUTO

REPO = "awesome-sparkx-i7"
PATH = "sparkx-i7/"
URL = "https://github.com/tiadiff/" + REPO
TITLE = "Creality SPARKX i7: tools, network ports, guides and fixes"
DESCRIPTION = ("Find the right tool for a Creality SPARKX i7: print costs, spaghetti detection, sounds, "
               "pen plotting and slicer fixes, with its network ports and the community list.")
H1 = "Tools for the Creality SPARKX i7"
LIST = "Awesome SparkX i7"

# What somebody wants to do, and the project that does it.
TASKS = [
    ("Know what each print cost", "Creality-SparkX-CronoPrint"),
    ("Stop a failed print", "Creality-Print-VisionAI"),
    ("See how long is left", "creality-sparkx-widgety"),
    ("Fix a slow Creality Print", "Creality-SparkX-Optimizer"),
    ("Change the start sound", "Creality-PrintMelody"),
    ("Draw with a pen", "Creality-SparkX-PenPlotter"),
    ("Check its size, or design a part", "SPARKX-i7-CFS-Nano-CAD-Files"),
]
TASKS += [(entry.get("guide", {}).get("subtitle", entry["tool"]["name"]), repo) for repo, entry in auto.new_projects(AUTO).items()
          if "printing" in entry["tool"]["filters"].split()]

PRINTER = [
    ("Build volume", "260 × 260 × 255 mm"),
    ("Hotends", "0.4 mm, hardened steel. Also 0.2, 0.6 and 0.8 mm"),
    ("Temperatures", "Up to 300 °C for the nozzle and 100 °C for the bed"),
    ("Colours", "Four, with one CFS Lite or one CFS Nano"),
    ("Fluidd in a browser", "Port 4408 of the printer’s address"),
    ("Moonraker, for programs", "Port 7125"),
    ("WebSocket of Creality", "Port 9999"),
    ("Camera (WebRTC)", "Port 8000"),
    ("Root access", "In the settings on the touchscreen. Off by default since firmware 1.1.2.4, and without it there is no SSH"),
]

SOURCES = [
    ("Creality FAQ", "https://wiki.creality.com/en/sparkx/i7/faq"),
    ("Firmware history", "https://wiki.creality.com/en/sparkx/i7/firmware-updates"),
]

SECTIONS = [
    ("When something goes wrong", "Error codes, known issues, clogs, layer shifts and maintenance"),
    ("Slicers and profiles", "Creality Print, OrcaSlicer and settings made for its hotends"),
    ("Filament and CFS", "Tags, spool managers and less waste at every colour change"),
    ("Monitoring and control", "Dashboards, cameras and timers"),
    ("Smart home", "Home Assistant and ioBroker"),
    ("Things to print", "Waste bins, CFS holders, cable guides and lights"),
    ("Official guides", "Setup, calibration, spare parts and firmware by Creality"),
    ("Community", "The subreddit and the forum of the printer"),
]


def anchor(heading):
    return URL + "#" + heading.lower().replace(" ", "-")


def hub_data(base, author, addresses):
    return {
        "@type": "CollectionPage", "name": H1, "url": f"{base}/{PATH}", "description": DESCRIPTION,
        "inLanguage": "en", "author": author, "isPartOf": {"@id": base + "/#website"},
        "about": {"@type": "Thing", "name": "Creality SPARKX i7"},
        "mainEntity": {
            "@type": "ItemList", "numberOfItems": len(TASKS),
            "itemListElement": [
                {"@type": "ListItem", "position": number, "name": name, "url": address}
                for number, (name, address) in enumerate(addresses, 1)
            ],
        },
    }


def body(tools, destination, icon, table):
    tasks = "".join(
        f'<li><p>{escape(task)}</p><h3><a href="{escape(destination(tools[repo]))}">{escape(tools[repo].name)} {icon("arrow")}</a></h3>'
        f'<p>{escape(tools[repo].summary)}</p></li>' for task, repo in TASKS)
    sections = "".join(
        f'<li><a href="{escape(anchor(name))}">{escape(name)} {icon("outside")}</a><p>{escape(text)}</p></li>' for name, text in SECTIONS)
    sources = " · ".join(f'<a href="{escape(url)}">{escape(name)}</a>' for name, url in SOURCES)
    return f"""
<main class="wrap app hub" id="main">
<p class="platform"><span class="tile list">{icon("list")}</span>3D printing · Free</p>
<h1>{H1}</h1>
<p class="tagline">Start from what you want to do</p>
<p>The SPARKX i7 runs Klipper behind the screen of Creality, so programs can read it and add to it. These tools are free and open source. None of them is made by Creality.
Looking for the community list? <a href="#list">Go to {LIST} ↓</a></p>
<ul class="tasks">{tasks}</ul>
<div class="guidance"><section><h2 id="printer">The printer in short</h2>{table("printer", (), PRINTER)}
<p class="from">Sources: {sources}</p></section>
<aside><h2>Before you slice with OrcaSlicer</h2>
<p>The start G-code of its SPARKX i7 profiles can drag the nozzle over the plate after the purge line. Read the open report before the first print.</p>
<nav aria-label="OrcaSlicer"><a href="https://github.com/OrcaSlicer/OrcaSlicer/issues/15201">Issue 15201 {icon("outside")}</a></nav></aside></div>
<section class="also" id="list"><h2>{LIST}: what the community has made</h2>
<p>Models, profiles, dashboards and reviews by other owners are in a list on GitHub, with a note on what has been tried on the i7. Something missing? <a href="{URL}/issues/new/choose">Suggest it</a>.</p>
<a class="button" href="{URL}#contents">Open the whole list {icon("outside")}</a>
<ul>{sections}</ul></section>
</main>"""
