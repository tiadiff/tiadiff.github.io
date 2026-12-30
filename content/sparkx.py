"""SPARKX i7 reference files. Dimensions and attribution follow the linked revision.

The four stored file sizes come from the Git tree. These are not release assets.
"""
from html import escape

REPO = "SPARKX-i7-CFS-Nano-CAD-Files"
REVISION = "57ea80f124143431dbe7bcbc633f3312dc34b5e3"
PATH = "sparkx-i7-cad/"
URL = "https://github.com/tiadiff/" + REPO
RAW = f"https://raw.githubusercontent.com/tiadiff/{REPO}/{REVISION}/"
LICENCE = f"{URL}/blob/{REVISION}/LICENSE"
PREVIEW = "/assets/apps/sparkx-i7-cad.webp"
TITLE = "Creality SPARKX i7 CAD and STL files with and without CFS Nano"
DESCRIPTION = ("Compare two unofficial Creality SPARKX i7 models, with and without CFS Nano. "
               "Download FreeCAD or STL files and check their static dimensions in millimetres.")

MODELS = [
    {
        "name": "Printer only",
        "dimensions": (469.6, 431.3, 456.3),
        "triangles": 556_653,
        "files": [
            ("i7/SPARKX-i7.FCStd", 7_254_625),
            ("i7/SPARKX-i7.stl", 27_832_734),
        ],
    },
    {
        "name": "Printer with CFS Nano",
        "dimensions": (547.9, 537.9, 648.5),
        "triangles": 751_957,
        "files": [
            ("i7-cfs-nano/SPARKX-i7-CFS-Nano.FCStd", 7_638_943),
            ("i7-cfs-nano/SPARKX-i7-CFS-Nano.stl", 37_597_934),
        ],
    },
]


def model_data(base, author):
    return [
        {
            "@type": "3DModel", "name": "SPARKX i7 · " + model["name"],
            "url": f"{base}/{PATH}#model-{index}", "author": author,
            "license": LICENCE, "image": base + PREVIEW,
            "encoding": [
                {"@type": "MediaObject", "contentUrl": RAW + filename,
                 "name": filename.split("/")[-1], "contentSize": f"{size} bytes"}
                for filename, size in model["files"]
            ],
        }
        for index,model in enumerate(MODELS, 1)
    ]


def model_card(index, model, size_label, icon):
    buttons = []
    for filename, size in model["files"]:
        kind = "FreeCAD" if filename.endswith(".FCStd") else "Binary STL"
        url = RAW + filename
        buttons.append(f'<a class="button" href="{escape(url)}" data-model-bytes="{size}">'
                       f'{icon("download")}<span>{kind}<small>{size_label(size)}</small>'
                       f'<span class="sr"> · {escape(model["name"])}</span></span></a>')
    spans = "".join(f'<div><dt>{axis} · {label}</dt><dd>{value:.1f} <small>mm</small></dd></div>'
                    for axis,label,value in zip("XYZ", ("width", "depth", "height"), model["dimensions"], strict=True))
    return f"""<article id="model-{index}">
<h2>{escape(model['name'])}</h2><p>{model['triangles']:,} triangles in the STL</p>
<dl class="measures">{spans}</dl><div class="choices">{''.join(buttons)}</div></article>"""


def body(size_label, icon):
    cards = "".join(model_card(index,model,size_label,icon) for index,model in enumerate(MODELS,1))
    first, second = MODELS
    extra_x, extra_y, extra_z = (b - a for a,b in zip(first["dimensions"],second["dimensions"], strict=True))
    return f"""
<main class="wrap app models-page" id="main">
<div class="compare-top">
<div><p class="platform"><span class="tile cube">{icon('cube')}</span>3D printing · Reference models</p>
<h1>SPARKX i7 CAD files</h1><p class="tagline">What changes with CFS Nano?</p>
<p>Compare the Creality SPARKX i7 printer on its own and with four spools, holders, tubes and cables.
Both models share the same origin. The second model is {extra_x:.1f} mm wider, {extra_y:.1f} mm deeper and {extra_z:.1f} mm taller in the pose shown.</p>
<a class="jump-to-demo" href="#model-options">Compare dimensions and files ↓</a>
<p class="note"><strong>Static dimensions, not operating clearances.</strong> These models are unofficial. The source estimates ±20 mm uncertainty for the reconstructed CFS Nano assembly. Allow room for bed and toolhead travel, cables, tubing and maintenance. Measure the real printer before making parts.</p></div>
<figure class="model-photo"><img src="{PREVIEW}" width="1160" height="733" alt="SPARKX i7 on its own on the left, with CFS Nano and four spools on the right.">
<figcaption>One file contains the whole configuration. Choose FreeCAD for groups or STL for a single mesh.</figcaption></figure></div>
<div class="model-choices" id="model-options">{cards}</div>
<div class="guidance"><section><h2>Which format do you need?</h2><ol>
<li><h3>FreeCAD for inspecting the assembly</h3><p>The printer is a reference mesh, not a parametric solid. The CFS Nano document groups the extra parts so you can hide the spools or tubing.</p></li>
<li><h3>STL for a mesh or a scene</h3><p>Use millimetres. STL does not store the FreeCAD groups or colours. The files are spatial references, not print-ready parts.</p></li>
<li><h3>Overlay without recentering</h3><p>Keep both origins unchanged. The XY origin lies between the feet, the feet sit on the XY plane and the printer faces negative Y.</p></li></ol>
<a href="{URL}/blob/{REVISION}/README.md#open-the-models">Import notes for FreeCAD, Blender and Fusion {icon('outside')}</a></section>
<aside><h2>Source and licence</h2>
<p>SPARKX i7 mechanical model: © 2026 深圳市创想三维科技股份有限公司 (Creality). This is an independent reconstruction, not an official Creality release.</p>
<p class="licence">The derivative models and their preview follow the <a href="{LICENCE}">Open Community License v1.1</a>, with no additional conditions. Review the restrictions on commercial use and redistribution.</p>
<nav aria-label="Reference files"><a href="{URL}">Project on GitHub {icon('outside')}</a>
<a href="{URL}/tree/{REVISION}">Exact file revision</a><a href="{URL}/issues">Report an issue</a></nav></aside></div>
<section class="also"><h2>More for the SPARKX i7</h2><ul>
<li><a href="/cronoprint/">CronoPrint {icon('arrow')}</a><p>Review print costs, filament usage and print history, or try the demo without a printer.</p></li>
<li><a href="https://github.com/tiadiff/awesome-sparkx-i7#contents">Awesome SparkX i7 {icon('outside')}</a><p>Community tools, profiles and guides for the printer.</p></li>
</ul></section></main>"""
