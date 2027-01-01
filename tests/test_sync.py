"""New projects and releases drafted from a README. No requests: GitHub is played by the functions below."""

import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import sync
from content import auto, draft, readme
from content.home import BY_HAND

ENGLISH = """<p align="center"><img src="docs/hero.png" width="700" alt="Sample Tool with two columns of colours and a copied code."></p>

# Sample Tool: pick a colour from any pixel of the screen

[![CI](https://github.com/tiadiff/sample/actions/workflows/ci.yml/badge.svg)](https://github.com/tiadiff/sample/actions) ![MIT](https://img.shields.io/badge/license-MIT-blue)

Sample Tool is a small colour picker for Windows 10 and 11. Point at the screen, press a key and paste the code of the colour in your editor.

**[Download](https://github.com/tiadiff/sample/releases/latest)** · [Install](#install) · [FAQ](#faq)

## Features

- **Live preview.** A magnifier shows the 8 pixels around the pointer.
- **Three formats**: HEX, RGB and HSL.
- It remembers the last colours, and never goes online.

## Install

1. Install the [.NET 10 Desktop Runtime](https://dotnet.microsoft.com/download/dotnet/10.0).
2. Extract the ZIP, then open `Sample.exe`. Windows can show a warning because the app is unsigned.
3. Press <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>C</kbd>.

## Good to know

- It reads only the screen, never your files.

## FAQ

### Does it work with two monitors?

Yes, also when they have a different scale. Move the pointer and the magnifier follows it.

### Can I change the shortcut?

Not yet. It is the most requested change, so look at the open issues before you ask for it.

## Build from source

You need the .NET 10 SDK. Run this:

```
dotnet build --configuration 42
```

## License

MIT
"""
ITALIAN = """# Calendario turni: i turni del mese su un foglio

Un piccolo programma per Windows che prepara il calendario dei turni di un negozio. Scrivi i nomi, scegli le ore e stampa il mese su un solo foglio.

## Cosa fa

- **Un foglio solo.** Il mese sta in una pagina A4.
- **Senza conti.** Le ore di ogni persona sono sommate da sole.

## Come si usa

1. Scarica lo ZIP ed estrai tutto in una cartella.
2. Apri `Turni.exe` e scrivi i nomi.
3. Premi Stampa.
"""


def project(name="sample-tool", **changes):
    return {
        "name": name, "description": "Colour picker for Windows: read the HEX, RGB or HSL code of any pixel on the screen with one shortcut.",
        "topics": ["color-picker", "colour", "csharp", "screen", "windows", "windows-11"], "language": "C#", "license": {"spdx_id": "MIT"},
        "default_branch": "main", "html_url": f"https://github.com/tiadiff/{name}", "homepage": "", "has_pages": False, "private": False,
        "fork": False, "archived": False, "disabled": False, "is_template": False, **changes,
    }


def release(tag="v1.2.0", *names, day="2027-01-05"):
    return {
        "tag_name": tag, "published_at": f"{day}T10:00:00Z", "draft": False, "prerelease": False, "html_url": f"https://github.com/x/{tag}",
        "assets": [{"name": name, "size": 1000 + number, "state": "uploaded"} for number, name in enumerate(names or ("Sample-1.2.0.zip",))],
    }


OTHERS = {"FreePDF": (["windows", "csharp", "pdf"], "windows"), "WindowSFix": (["windows", "screen", "csharp"], "windows"), "MacTorrent": (["macos"], "mac")}


class Reader(unittest.TestCase):
    def test_words_without_markup(self):
        for source, expected in (
            ("See the [.NET runtime](https://x.y) , **now** .", "See the .NET runtime, now."),
            ("`a_b` and _so_ on ![x](y.png) 🚀", "a_b and so on"), ("<kbd>Ctrl</kbd> + <kbd>C</kbd>", "Ctrl + C"),
            ("names such as snake_case_name stay", "names such as snake_case_name stay"),
        ):
            self.assertEqual(readme.plain(source), expected)

    def test_structure(self):
        sections = readme.parse(ENGLISH)
        self.assertEqual(sections[0].title, "Sample Tool: pick a colour from any pixel of the screen")
        self.assertEqual([block.kind for block in sections[0].blocks], ["picture", "text", "text"])
        self.assertEqual(readme.parse("# GBZ in C#\n\ntext")[0].title, "GBZ in C#")
        table = readme.parse("# T\n\n| A | B |\n| --- | --- |\n| `x\\|y` | 2 |\n")[0].blocks[0]
        self.assertEqual(table.data, (["A", "B"], [["x|y", "2"]]))
        self.assertEqual(readme.sentences("It needs .NET 8. Use e.g. Edge. Done!"), ["It needs .NET 8.", "Use e.g. Edge.", "Done!"])


class Draft(unittest.TestCase):
    def setUp(self):
        self.entry = draft.draft(project(), ENGLISH, release(), OTHERS)
        self.guide = self.entry["guide"]

    def test_what_search_engines_show(self):
        self.assertEqual(self.entry["tool"]["name"], "Sample Tool")
        # The introduction names more topics than the heading, and the system too.
        self.assertEqual(self.guide["title"], "Sample Tool: small colour picker for Windows 10 and 11")
        self.assertEqual(self.guide["subtitle"], "Pick a colour from any pixel of the screen")
        self.assertTrue(120 <= len(self.guide["description"]) <= 160, self.guide["description"])
        self.assertEqual(self.entry["tool"]["filters"], "windows")
        self.assertEqual(self.guide["platform"], "Windows 10 or 11")
        self.assertEqual(self.guide["related"][0], "WindowSFix")

    def test_sections(self):
        self.assertEqual([title for title, *_ in self.guide["steps"]], ["Install the .NET 10 Desktop Runtime", "Extract the ZIP, then open Sample.exe", "Press Ctrl + Shift + C"])
        self.assertEqual(self.guide["features"][0], ["Live preview", "A magnifier shows the 8 pixels around the pointer."])
        self.assertEqual(self.guide["tip"][0], "Does it work with two monitors?")
        self.assertEqual(self.guide["questions"][0][0], "Can I change the shortcut?")
        self.assertEqual(self.guide["requirements"], [[".NET 10 Desktop Runtime", "https://dotnet.microsoft.com/download/dotnet/10.0"]])
        self.assertIn("unsigned", self.guide["note"])
        self.assertEqual(self.guide["files"], [["Download for Windows", "Sample-1.2.0.zip", 1000]])

    def test_nothing_is_invented(self):
        words = json.dumps({key: value for key, value in self.guide.items() if key not in ("facts", "files", "hint", "tag", "published")})
        known = ENGLISH + project()["description"]
        for number in set(re.findall(r"(?<![\w.])\d+(?![\w.])", words)):
            self.assertIn(number, known)
        self.assertNotIn("42", words)  # Building the program is not for who downloads it

    def test_italian(self):
        entry = draft.draft(project("turni", description=None, topics=["windows"]), ITALIAN, None, OTHERS)
        self.assertEqual(entry["tool"]["language"], "it")
        self.assertEqual(entry["guide"]["button"], "Scarica il codice")
        self.assertEqual(entry["guide"]["branch"], "main")
        self.assertTrue(80 <= len(entry["guide"]["description"]) <= 160)

    def test_old_numbers_in_the_description(self):
        stale = project(description="Colour picker for Windows with 12 formats, for any pixel on the screen and for any editor.")
        entry = draft.draft(stale, ENGLISH, release(), OTHERS)
        self.assertEqual(entry["doubts"], ["12 formats for"])
        self.assertNotIn("12", entry["guide"]["description"] + entry["tool"]["summary"])
        self.assertEqual(draft.unconfirmed("For Windows 11 and 10, in one click: 8 pixels", ENGLISH), [])

    def test_short_readme(self):
        with self.assertRaises(ValueError):
            draft.draft(project(), "# Soon", None, OTHERS)

    def test_cuts(self):
        text = "Change the start, end and alert sounds of a printer with a piano roll on your PC"
        for limit in range(20, 80):
            cut = draft.fit(text, limit)
            self.assertLessEqual(len(cut), limit)
            self.assertTrue(text.startswith(cut) and text[len(cut):][:1] in ("", " ", ","), cut)


class Releases(unittest.TestCase):
    def test_programs_only(self):
        found = draft.files_of(release("v2", "App-arm64.zip", "App-x64.zip", "App-x64-symbols.zip", "SHA256SUMS.txt", "App.png", "ffmpeg-src.tar.gz"), "windows", "en")
        self.assertEqual([item[:2] for item in found], [["Windows · x64", "App-x64.zip"], ["Windows · ARM64", "App-arm64.zip"]])
        self.assertEqual(draft.files_of(release("v2", "App.dmg"), "mac", "it")[0][0], "Scarica per Mac")

    def test_small_releases(self):
        self.assertTrue(draft.same_line("v1.1.5", "v1.1.6"))
        for old, new in (("v1.1.5", "v1.2.0"), ("v1.1.5", "v1.1.4"), ("preview", "v1.0.1"), ("v1.0", "v1.1")):
            self.assertFalse(draft.same_line(old, new))
        known = [["Apple", "App-1.0.1-arm.zip", 1], ["Intel", "App-1.0.1-intel.zip", 2]]
        self.assertEqual([item[1] for item in draft.same_files(known, release("v1.0.2", "App-1.0.2-intel.zip", "App-1.0.2-arm.zip"), "mac", "en")],
                         ["App-1.0.2-arm.zip", "App-1.0.2-intel.zip"])
        self.assertIsNone(draft.same_files(known, release("v1.0.2", "App-1.0.2.zip"), "mac", "en"))


class Entries(unittest.TestCase):
    def test_a_guide_written_by_hand_wins(self):
        repo = "FreePDF"
        tag = auto.BY_HAND[repo]["tag"]
        for over, used in ((tag, True), ("v0.0.1", False), (None, False)):
            with patch.object(auto, "saved", return_value={repo: {"over": over, "tool": {}} if over else {"tool": {}}}):
                self.assertEqual(repo in auto.read(BY_HAND), used)
        with patch.object(auto, "saved", return_value={"new": {"tool": {"name": "A"}, "keep": {"tool": {"name": "B"}}}}):
            self.assertEqual(auto.read(BY_HAND)["new"]["tool"]["name"], "B")


class Synchronise(unittest.TestCase):
    """The whole catalog, with one repository for every case."""

    def run_plan(self, extra, latest, excluded=(), saved=None, page=""):
        projects = {repo: project(repo, topics=["windows", "screen"]) for repo in BY_HAND} | {item["name"]: item for item in extra}
        known = {repo: release(guide["tag"]) for repo, guide in auto.BY_HAND.items() if "tag" in guide}
        with patch.object(sync, "latest", side_effect=lambda repo: {**known, **latest}.get(repo)), \
                patch.object(sync, "ask", return_value=None), patch.object(auto, "saved", return_value=saved or {}), \
                patch.object(sync, "readme_of", return_value=("README.md", ENGLISH)), patch.object(sync, "own_page", return_value=page):
            return sync.plan(projects, excluded)

    def test_only_own_living_projects(self):
        extra = [project("sample"), *(project(f"no-{field}", **{field: True}) for field in ("fork", "archived", "private", "disabled", "is_template")),
                 project("unwanted"), project("tiadiff"), project("hidden", topics=["windows", "no-site"])]
        entries, waiting, _ = self.run_plan(extra, {}, excluded={"unwanted"})
        self.assertEqual(list(entries), ["sample"])
        entries, _, _ = self.run_plan([project("own-fork", fork=True, topics=["windows", "screen", "on-site"])], {})
        self.assertNotIn("on-site", entries["own-fork"]["guide"]["keywords"])
        entries, waiting, _ = self.run_plan(extra, {}, excluded={"unwanted"})
        self.assertEqual(entries["sample"]["guide"]["slug"], "sample-tool")
        self.assertEqual(waiting, {})

    def test_a_project_with_its_own_site_gets_only_a_card(self):
        entries, _, _ = self.run_plan([project("Own", has_pages=True)], {}, page="/Own/")
        self.assertNotIn("guide", entries["Own"])
        self.assertEqual(entries["Own"]["tool"]["path"], "/Own/")

    def test_two_projects_never_share_a_page(self):
        entries, waiting, _ = self.run_plan([project("first"), project("second")], {})
        self.assertEqual(list(entries), ["first"])
        self.assertIn("already used", waiting["second"])

    def test_small_and_large_releases(self):
        repo = "Ai-SceneExplainer"
        tag = auto.BY_HAND[repo]["tag"]
        major, minor, patch_number = draft.version_of(tag)
        small, large = f"v{major}.{minor}.{patch_number + 1}", f"v{major + 1}.0.0"
        entries, _, _ = self.run_plan([], {repo: release(small, f"Scene-Explainer-{small}.zip")})
        self.assertEqual(entries[repo], {"release": {"tag": small, "files": [[auto.BY_HAND[repo]["files"][0][0], f"Scene-Explainer-{small}.zip", 1000]]}, "over": tag})
        entries, _, _ = self.run_plan([], {repo: release(large, f"Scene-Explainer-{large}.zip")})
        self.assertEqual((entries[repo]["over"], entries[repo]["guide"]["tag"]), (tag, large))
        self.assertEqual(entries[repo]["guide"]["slug"], auto.BY_HAND[repo]["slug"])

    def test_files_are_written_once(self):
        item = project("sample")
        projects = {repo: project(repo, topics=["windows", "screen"]) for repo in BY_HAND} | {"sample": item}
        known = {repo: release(guide["tag"]) for repo, guide in auto.BY_HAND.items() if "tag" in guide}
        with tempfile.TemporaryDirectory() as folder, patch.object(auto, "FOLDER", Path(folder)), patch.object(sync, "repositories", return_value=projects), \
                patch.object(sync, "latest", side_effect=known.get), patch.object(sync, "readme_of", return_value=("README.md", ENGLISH)), \
                patch.object(sync, "ask", return_value=None), patch.object(sync, "illustrate"):
            self.assertEqual([entry["repo"] for entry in sync.synchronise(set(), False)["added"]], ["sample"])
            target = Path(folder) / "sample.json"
            first = target.read_bytes()
            again = sync.synchronise(set(), False)
            self.assertEqual([again[key] for key in ("added", "rewritten", "released", "refreshed", "removed")], [[]] * 5)
            self.assertEqual(target.read_bytes(), first)
            del projects["sample"]
            self.assertEqual(sync.synchronise(set(), False)["removed"][0]["repo"], "sample")
            self.assertFalse(target.exists())

    def test_only_empty_fields_are_completed(self):
        entry = {"tool": {"name": "S", "path": "/sample-tool/", "summary": "s"}, "guide": {"description": "d"}}
        for homepage, topics, sent in (("", [], {"PATCH", "PUT"}), ("https://example.com", ["a", "b", "c", "d", "e"], set())):
            projects = {repo: project(repo) for repo in BY_HAND} | {"sample": project("sample", homepage=homepage, topics=topics)}
            with patch.object(sync, "repositories", return_value=projects), patch.object(auto, "read", return_value={"sample": entry}), \
                    patch.object(sync, "fetch", side_effect=lambda url, limit: (url, b"")), patch.object(sync, "readme_of", return_value=("README.md", ENGLISH)), \
                    patch.object(sync, "ask", return_value={}) as ask:
                sync.finish()
                self.assertEqual({call.kwargs["method"] for call in ask.call_args_list}, sent)
                self.assertNotIn("description", {key for call in ask.call_args_list for key in call.kwargs["body"]})


if __name__ == "__main__":
    unittest.main()
