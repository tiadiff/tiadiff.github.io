"""Offline unit tests. No GitHub or download requests."""

import unittest
from copy import deepcopy
from datetime import date
from importlib import import_module
from unittest.mock import patch

from build import BASE, LANGUAGES, long_date
from refresh import decide
from indexnow import targets
from content import handbook
from content.releases import REPO, find_release, from_github, megabytes, parts, validated


def release(version="0.16.0"):
    name = f"HEVC-HEIC-and-More-LibreCodec-{version}.zip"
    return {
        "tag_name": "v" + version, "published_at": "2026-12-31T12:30:01Z", "draft": False, "prerelease": False,
        "assets": [
            {"name": name[:-4] + "-symbols.zip", "state": "uploaded"},
            {"name": name, "size": 12345678, "state": "uploaded",
             "browser_download_url": f"{REPO}/releases/download/v{version}/{name}"},
        ],
    }


class StableRelease(unittest.TestCase):
    def test_selects_only_the_named_archive(self):
        item = from_github(release())
        self.assertEqual(item["version"], "0.16.0")
        self.assertTrue(item["url"].endswith("/HEVC-HEIC-and-More-LibreCodec-0.16.0.zip"))
        self.assertEqual(item["size"], 12345678)
        self.assertEqual(item["date"], "2026-12-31")

    def test_release_rejections(self):
        for changes in (
            {"prerelease": True}, {"draft": True}, {"prerelease": None}, {"draft": None},
            {"tag_name": "0.16.0"}, {"tag_name": "v0.16.0-rc.1"}, {"tag_name": "v0.16"},
            {"tag_name": "v0.17.0"}, {"tag_name": "v0.016.0"}, {"published_at": "2026-02-29T00:00:00Z"},
            {"assets": []}, {"assets": release()["assets"][0:1]}, {"assets": release()["assets"] * 2},
        ):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                from_github({**release(), **changes})

    def test_asset_rejections(self):
        candidate = release()
        url = candidate["assets"][1]["browser_download_url"]
        for changes in (
            {"name": "other.zip"}, {"state": "new"}, {"size": 0}, {"size": -1}, {"size": True}, {"size": 8.5},
            {"browser_download_url": url.replace("github.com", "example.com")},
            {"browser_download_url": url.replace("v0.16.0", "v0.15.0")}, {"browser_download_url": url + "?other"},
        ):
            item = deepcopy(candidate)
            item["assets"][1].update(changes)
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                from_github(item)

    def test_offline_does_not_make_requests(self):
        with patch("content.releases.urllib.request.urlopen") as fetch:
            saved = find_release(offline=True)
            fetch.assert_not_called()
            self.assertEqual(saved, validated(saved))
            fetch.side_effect = OSError("offline")
            self.assertEqual(find_release(), saved)
            with self.assertRaises(OSError):
                find_release(required=True)

    def test_guides_are_gated_together(self):
        self.assertLess(parts("0.9.9"), parts("0.16.0"))
        for code in LANGUAGES:
            module = import_module(f"content.librecodec_{code}")
            for tag, expected in (("0.15.99", 0), ("0.16.0", 7), ("0.17.1", 7), ("1.0.0", 7)):
                with self.subTest(code=code, tag=tag):
                    records = handbook.guides(module, from_github(release(tag)))
                    self.assertEqual(len(records), expected)
                    self.assertEqual(len({item["slug"] for item in records.values()}), expected)
                    for key, item in records.items():
                        self.assertIn("0.16.0", item["body"])
                        self.assertNotIn(item["slug"], module.LANGUAGE["slugs"].values())
                        self.assertTrue(item["faq"] and item["sources"], key)


class Refresh(unittest.TestCase):
    def test_scheduled_updates_skip_identical_snapshots(self):
        current = from_github(release())
        live = dict(current, revision="first")
        self.assertFalse(decide(current, live, "first", poll=True)["rebuild"])
        self.assertTrue(decide(current, live, "second", poll=True)["rebuild"])
        self.assertTrue(decide(current, live, "first", poll=False)["rebuild"])
        self.assertFalse(decide(current, live, "first", poll=False)["updated"])
        self.assertTrue(decide(current, None, "first", poll=True)["rebuild"])
        self.assertTrue(decide(dict(current, size=1234), live, "first", poll=True)["updated"])
        newer = from_github(release("0.17.0"))
        self.assertTrue(decide(newer, live, "first", poll=True)["updated"])
        with self.assertRaises(ValueError):
            decide(from_github(release("0.15.0")), live, "first", poll=False)

    def test_display_sizes(self):
        for code in LANGUAGES:
            decimal = "." if code in ("en", "ja", "ko") else ","
            self.assertEqual(megabytes(19151025, code), "19" + decimal + "2")
        self.assertEqual(megabytes(23350000), "23.4")
        self.assertEqual(megabytes(23349999), "23.3")

    def test_release_notifications_do_not_include_other_projects_or_the_checker(self):
        pages = [(BASE + path, "2000-01-01") for path in [
            "/", "/librecodec/", "/librecodec/it/", "/librecodec/check-file-format/",
            "/librecodec/it/riconosci-formato/", "/dread-light/", "/WindowSFix/",
        ]]
        self.assertEqual(targets(pages, release=True, today=False), pages[:3])
        self.assertEqual(targets(pages, today=True), [])


class Languages(unittest.TestCase):
    def test_ui_and_guide_fields_in_every_language(self):
        example = import_module("content.librecodec_en")
        for code in LANGUAGES:
            module = import_module(f"content.librecodec_{code}")
            with self.subTest(code=code):
                self.assertEqual(module.LANGUAGE["code"], code)
                self.assertEqual(module.LANGUAGE["html"][:2], code)
                self.assertEqual(module.LANGUAGE["slugs"].keys(), example.LANGUAGE["slugs"].keys())
                for field in ("COMMON", "HOME", "CHECK", "HEVC", "HEIC", "SOUND", "JXL", "AV1", "WORKSHOP"):
                    localized = getattr(module, field)
                    self.assertEqual(localized.keys(), getattr(example, field).keys(), field)
                    self.assertTrue(all(localized.values()), field)
                self.assertEqual(module.CHECK["advice"].keys(), example.CHECK["advice"].keys())
                self.assertTrue(all(module.CHECK["advice"].values()))
                self.assertIn("{size}", module.COMMON["download_note"])
                self.assertIn("{version}", module.COMMON["version"])
                self.assertIn("{date}", module.COMMON["checked"])
                for key, article in module.WORKSHOP["articles"].items():
                    self.assertEqual(article.keys(), example.WORKSHOP["articles"][key].keys(), key)
                    self.assertEqual(len(article["steps"]), 3)
                    self.assertTrue(all(article.values()) and all(article["steps"]))
                    if code != "en":
                        self.assertNotEqual(article["answer"], example.WORKSHOP["articles"][key]["answer"])

    def test_calendar_order_and_inflection(self):
        day = date(2026, 12, 31)
        for code, expected in {"ja": "2026年12月31日", "ko": "2026년 12월 31일",
                               "pl": "31 grudnia 2026", "nl": "31 december 2026"}.items():
            self.assertEqual(long_date(day, code), expected)
