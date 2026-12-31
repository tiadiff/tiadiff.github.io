"""Cheap release check for GitHub Pages. Keep the last good deployment if a check fails."""

import json
import os
import urllib.error
import urllib.request
from pathlib import Path

from content.releases import find_release, parts, validated

MANIFEST = "https://tiadiff.github.io/librecodec/release.json"


def published():
    request = urllib.request.Request(MANIFEST, headers={"Cache-Control": "no-cache", "User-Agent": "tiadiff.github.io"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            record = json.load(response)
    except urllib.error.HTTPError as problem:
        if problem.code == 404:  # First deployment of the manifest
            return None
        raise
    return {**validated(record), "revision": record["revision"]}


def decide(release, live, revision, *, poll):
    """Do not confuse a new site commit with a change of the published ZIP."""
    current = validated(release)
    if live is not None and parts(current["version"]) < parts(live["version"]):
        raise ValueError("refusing to replace the published LibreCodec with an older version")
    changed = live is None or current != validated(live)
    rebuild = not poll or changed or live.get("revision") != revision
    return {"rebuild": rebuild, "updated": changed, "record": current}


def main():
    release = find_release(required=True)
    result = decide(release, published(), os.environ["GITHUB_SHA"], poll=os.environ.get("POLL_ONLY") == "true")
    print(f"LibreCodec {release['version']} · release changed: {result['updated']} · build: {result['rebuild']}")
    with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
        for name, value in result.items():
            print(f"{name}={json.dumps(value, separators=(',', ':'))}", file=output)


if __name__ == "__main__":
    main()
