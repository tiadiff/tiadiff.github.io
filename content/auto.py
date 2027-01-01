"""What sync.py has found on GitHub: new projects, and releases newer than the guides written by hand.

One file for each project in content/auto, with the name of its repository:
  tool, guide   the card and the page drafted from the README. Without guide, the project has a page of its own
  release       tag and files of a small release: the texts written by hand still hold
  over          the release that the guide written by hand describes. Update that guide, and this file no longer counts
  keep          corrections, as {"tool": {...}, "guide": {...}}. They always win, and sync.py does not touch them
  added, made   when it has been added, and what its pictures were made from

A card or a guide written by hand for the same project wins.
"""

import json
from pathlib import Path

from content import apps, apps_browser, apps_desktop, apps_printing

FOLDER = Path(__file__).resolve().parent / "auto"
FILES = {
    "content/apps.py": apps.APPS,
    "content/apps_desktop.py": apps_desktop.APPS,
    "content/apps_printing.py": apps_printing.APPS,
    "content/apps_browser.py": apps_browser.APPS,
}
BY_HAND = {repo: app for group in FILES.values() for repo, app in group.items()}


def described(guide):
    """What a guide written by hand offers: a release, or the code of a branch."""
    return guide.get("tag") or f"branch {guide['branch']}"


def saved():
    """All the files, also the ones that no longer count."""
    return {path.stem: json.loads(path.read_text(encoding="utf-8")) for path in sorted(FOLDER.glob("*.json"))}


def corrected(entry):
    """The entry with the corrections made by somebody."""
    for part, values in entry.get("keep", {}).items():
        if part in entry:
            entry = {**entry, part: {**entry[part], **values}}
    return entry


def read(known):
    """The entries to use. known: the repositories that have a card written by hand."""
    found = {}
    for repo, entry in saved().items():
        over = entry.get("over")
        if (repo in BY_HAND and over == described(BY_HAND[repo])) if repo in known else not over:
            found[repo] = corrected(entry)
    return found


def cards(tools, found):
    """The cards written by hand, brought up to date, and then the new ones from the latest."""
    known = {tool.repo for tool in tools}
    changed = [tool._replace(**found[tool.repo].get("tool", {})) if tool.repo in found else tool for tool in tools]
    new = sorted((repo for repo in found if repo not in known), key=lambda repo: found[repo].get("added", ""), reverse=True)
    return changed + [type(tools[0])(**found[repo]["tool"]) for repo in new]


def new_projects(found):
    """The projects that only have texts drafted from their README."""
    return {repo: entry for repo, entry in found.items() if "over" not in entry}
