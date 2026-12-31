"""Choose one published LibreCodec build, never an intermediate build or a symbols ZIP."""

import json
import os
import re
import urllib.request
from datetime import date, datetime
from pathlib import Path

PROJECT = "tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS"
REPO = f"https://github.com/{PROJECT}"
LATEST = f"https://api.github.com/repos/{PROJECT}/releases/latest"
SNAPSHOT = Path(__file__).resolve().parents[1] / "release.json"
VERSION = re.compile(r"(?:0|[1-9][0-9]{0,8})(?:\.(?:0|[1-9][0-9]{0,8})){2}")


def parts(version):
    if not isinstance(version, str) or not VERSION.fullmatch(version):
        raise ValueError("expected a stable three-part version")
    return tuple(map(int, version.split(".")))


def archive_name(version):
    return f"HEVC-HEIC-and-More-LibreCodec-{version}.zip"


def validated(record):
    version = record["version"]
    parts(version)
    expected = f"{REPO}/releases/download/v{version}/{archive_name(version)}"
    if record["url"] != expected:
        raise ValueError("unexpected LibreCodec download URL")
    if type(record["size"]) is not int or not 0 < record["size"] <= 2**53 - 1:
        raise ValueError("expected a positive archive size in bytes")
    if date.fromisoformat(record["date"]).isoformat() != record["date"]:
        raise ValueError("expected a calendar date")
    return {key: record[key] for key in ("version", "date", "url", "size")}


def from_github(release):
    if release.get("draft") is not False or release.get("prerelease") is not False:
        raise ValueError("not a stable release")
    tag = release["tag_name"]
    if not isinstance(tag, str) or not tag.startswith("v"):
        raise ValueError("missing v prefix")
    version = tag[1:]
    parts(version)
    published = release["published_at"]
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", published):
        raise ValueError("expected the GitHub UTC publication time")
    day = datetime.fromisoformat(published).date()
    assets = [item for item in release["assets"] if item.get("name") == archive_name(version)]
    if len(assets) != 1 or assets[0].get("state") != "uploaded":
        raise ValueError("missing or incomplete LibreCodec archive")
    return validated({
        "version": version, "date": day.isoformat(),
        "url": assets[0]["browser_download_url"], "size": assets[0]["size"],
    })


def find_release(offline=False, *, required=False):
    known = validated(json.loads(SNAPSHOT.read_text(encoding="utf-8")))
    if offline:
        return known
    request = urllib.request.Request(LATEST, headers={
        "Accept": "application/vnd.github+json", "User-Agent": "tiadiff.github.io", "Cache-Control": "no-cache",
    })
    if os.environ.get("GITHUB_TOKEN"):
        request.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
    try:
        with urllib.request.urlopen(request, timeout=20) as answer:
            result = from_github(json.load(answer))
        if parts(result["version"]) < parts(known["version"]):
            raise ValueError("the API returned an older release")
        return result
    except (OSError, KeyError, ValueError, TypeError, AttributeError) as problem:
        if required:
            raise
        print(f"Cannot confirm the release ({problem}): using version {known['version']}")
        return known


def megabytes(size, code="en"):
    """Decimal MB to one place, with the same half-up rounding as the browser."""
    value = (size + 50_000) // 100_000
    separator = "." if code in ("en", "ja", "ko") else ","
    return f"{value // 10}{separator}{value % 10}"
