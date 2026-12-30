"""Unit tests for _tools/fetch_audio.py (offline, zero network calls)."""
from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
import urllib.request
from pathlib import Path
from unittest import mock

TOOLS_DIR = Path(__file__).resolve().parents[1]
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import fetch_audio as fa  # noqa: E402


SAMPLE_OPENVERSE_RESPONSE = {
    "result_count": 3,
    "results": [
        {
            "id": "ov-cc0-footstep",
            "title": "footstep on wood | foley.wav",
            "foreign_landing_url": "https://freesound.org/people/martian/sounds/19292",
            "url": "https://cdn.freesound.org/previews/19/19292_84709-hq.mp3",
            "creator": "martian",
            "license": "cc0",
            "license_version": "1.0",
            "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
            "provider": "freesound",
            "source": "freesound",
            "filesize": 380215,
            "filetype": "mp3",
            "duration": 17000,
            "alt_files": [
                {
                    "url": "https://freesound.org/apiv2/sounds/19292/download/",
                    "filesize": 1505462,
                    "filetype": "wav",
                    "sample_rate": 44100,
                }
            ],
        },
        {
            "id": "ov-by-door",
            "title": "Door Creak",
            "foreign_landing_url": "https://freesound.org/people/alice/sounds/20001",
            "url": "https://cdn.freesound.org/previews/20/20001_123-hq.mp3",
            "creator": "alice",
            "license": "by",
            "license_version": "4.0",
            "license_url": "https://creativecommons.org/licenses/by/4.0/",
            "provider": "freesound",
            "source": "freesound",
            "filesize": 120000,
            "filetype": "mp3",
            "duration": 3500,
            "alt_files": [],
        },
        {
            "id": "ov-nc-rain",
            "title": "Night Rain NC",
            "foreign_landing_url": "https://freesound.org/people/bob/sounds/30001",
            "url": "https://cdn.freesound.org/previews/30/30001_123-hq.mp3",
            "creator": "bob",
            "license": "by-nc",
            "license_version": "4.0",
            "provider": "freesound",
            "source": "freesound",
            "filesize": 200000,
            "filetype": "mp3",
            "duration": 12000,
            "alt_files": [],
        },
    ],
}


SAMPLE_FREESOUND_RESPONSE = {
    "count": 2,
    "results": [
        {
            "id": 19292,
            "name": "footstep on wood foley.wav",
            "username": "martian",
            "license": "http://creativecommons.org/publicdomain/zero/1.0/",
            "duration": 1.7,
            "type": "wav",
            "filesize": 1505462,
            "url": "https://freesound.org/people/martian/sounds/19292/",
            "download": "https://freesound.org/apiv2/sounds/19292/download/",
            "previews": {
                "preview-hq-mp3": "https://cdn.freesound.org/previews/19/19292_84709-hq.mp3",
                "preview-hq-ogg": "https://cdn.freesound.org/previews/19/19292_84709-hq.ogg",
            },
        },
        {
            "id": 99999,
            "name": "bad license clip.wav",
            "username": "mallory",
            "license": "https://creativecommons.org/licenses/by-nc/4.0/",
            "duration": 2.0,
            "type": "wav",
            "filesize": 50000,
            "url": "https://freesound.org/people/mallory/sounds/99999/",
            "download": "https://freesound.org/apiv2/sounds/99999/download/",
            "previews": {
                "preview-hq-mp3": "https://cdn.freesound.org/previews/99/99999-hq.mp3",
            },
        },
    ],
}


class TestLicenseClassification(unittest.TestCase):
    def test_cc0_variants_allowed_by_default(self):
        for raw in (
            "cc0",
            "CC0 1.0",
            "http://creativecommons.org/publicdomain/zero/1.0/",
            "https://creativecommons.org/publicdomain/zero/1.0/",
        ):
            info = fa.classify_license(raw)
            self.assertEqual(info["code"], "CC0 1.0")
            self.assertTrue(fa.is_license_allowed(info, allow_cc_by=False))
            self.assertFalse(info["attribution_required"])

    def test_cc_by_requires_explicit_flag(self):
        for raw in (
            "by",
            "CC BY 4.0",
            "https://creativecommons.org/licenses/by/4.0/",
            "http://creativecommons.org/licenses/by/3.0/",
        ):
            info = fa.classify_license(raw)
            self.assertTrue(info["code"].startswith("CC BY"))
            self.assertFalse(fa.is_license_allowed(info, allow_cc_by=False))
            self.assertTrue(fa.is_license_allowed(info, allow_cc_by=True))
            self.assertTrue(info["attribution_required"])

    def test_restricted_licenses_always_rejected(self):
        for raw in (
            "by-nc",
            "https://creativecommons.org/licenses/by-nc/4.0/",
            "by-sa",
            "CC BY-SA 4.0",
            "https://creativecommons.org/licenses/sampling+/1.0/",
            "RemArc",
            "unknown",
            "",
        ):
            info = fa.classify_license(raw)
            self.assertFalse(fa.is_license_allowed(info, allow_cc_by=False), msg=raw)
            self.assertFalse(fa.is_license_allowed(info, allow_cc_by=True), msg=raw)


class TestParsingAndFiltering(unittest.TestCase):
    def test_parse_openverse_results_filters_license_and_flags_preview(self):
        items = fa.parse_openverse_results(
            SAMPLE_OPENVERSE_RESPONSE,
            allow_cc_by=False,
            min_duration=None,
            max_duration=None,
            lossless_only=False,
            has_oauth=False,
        )
        self.assertEqual(len(items), 1)
        item = items[0]
        self.assertEqual(item["id"], "ov-cc0-footstep")
        self.assertAlmostEqual(item["duration_sec"], 17.0)
        self.assertEqual(item["download_url"], "https://cdn.freesound.org/previews/19/19292_84709-hq.mp3")
        self.assertEqual(item["filetype"], "mp3")
        self.assertTrue(item["is_preview"])
        self.assertEqual(item["original_url"], "https://freesound.org/apiv2/sounds/19292/download/")
        self.assertEqual(item["original_filetype"], "wav")

    def test_parse_openverse_allow_cc_by_includes_attribution(self):
        items = fa.parse_openverse_results(
            SAMPLE_OPENVERSE_RESPONSE,
            allow_cc_by=True,
            min_duration=1.0,
            max_duration=5.0,
            lossless_only=False,
            has_oauth=False,
        )
        self.assertEqual([i["id"] for i in items], ["ov-by-door"])
        self.assertTrue(items[0]["attribution_required"])

    def test_parse_openverse_lossless_only_requires_oauth_for_alt_wav(self):
        without_oauth = fa.parse_openverse_results(
            SAMPLE_OPENVERSE_RESPONSE,
            allow_cc_by=False,
            min_duration=None,
            max_duration=None,
            lossless_only=True,
            has_oauth=False,
        )
        self.assertEqual(without_oauth, [])
        with_oauth = fa.parse_openverse_results(
            SAMPLE_OPENVERSE_RESPONSE,
            allow_cc_by=False,
            min_duration=None,
            max_duration=None,
            lossless_only=True,
            has_oauth=True,
        )
        self.assertEqual(len(with_oauth), 1)
        self.assertFalse(with_oauth[0]["is_preview"])
        self.assertEqual(with_oauth[0]["filetype"], "wav")

    def test_parse_freesound_prefers_original_only_with_oauth(self):
        preview_items = fa.parse_freesound_results(
            SAMPLE_FREESOUND_RESPONSE,
            allow_cc_by=False,
            min_duration=None,
            max_duration=None,
            lossless_only=False,
            has_oauth=False,
        )
        self.assertEqual(len(preview_items), 1)
        self.assertTrue(preview_items[0]["is_preview"])
        self.assertEqual(preview_items[0]["filetype"], "mp3")

        orig_items = fa.parse_freesound_results(
            SAMPLE_FREESOUND_RESPONSE,
            allow_cc_by=False,
            min_duration=None,
            max_duration=None,
            lossless_only=True,
            has_oauth=True,
        )
        self.assertEqual(len(orig_items), 1)
        self.assertFalse(orig_items[0]["is_preview"])
        self.assertEqual(orig_items[0]["filetype"], "wav")


class TestLocalSearchAndSafety(unittest.TestCase):
    def test_local_search_ranks_lossless_first_and_ignores_non_audio(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "footstep_wet.mp3").write_bytes(b"mp3data")
            sub = root / "Sonniss" / "Foley"
            sub.mkdir(parents=True)
            (sub / "footstep_wet_01.wav").write_bytes(b"RIFFdata")
            (sub / "footstep_wet_notes.txt").write_text("ignore", encoding="utf-8")
            (sub / "door_slam.wav").write_bytes(b"RIFFdoor")

            hits = fa.search_local_dirs("footstep wet", [root], lossless_only=False, limit=10)
            self.assertEqual(len(hits), 2)
            self.assertEqual(hits[0]["filetype"], "wav")
            self.assertFalse(hits[0]["is_preview"])
            self.assertEqual(hits[1]["filetype"], "mp3")

            lossless_hits = fa.search_local_dirs("footstep wet", [root], lossless_only=True, limit=10)
            self.assertEqual([h["filetype"] for h in lossless_hits], ["wav"])

    def test_sanitize_filename_blocks_path_traversal(self):
        name = fa.build_safe_filename("../../etc/passwd\nweird", ".wav")
        self.assertNotIn("..", name)
        self.assertNotIn("/", name)
        self.assertNotIn("\\", name)
        self.assertTrue(name.endswith(".wav"))

    def test_validate_remote_url_requires_https(self):
        with self.assertRaises(ValueError):
            fa.validate_remote_url("http://cdn.freesound.org/previews/1/1.mp3")
        with self.assertRaises(ValueError):
            fa.validate_remote_url("file:///etc/passwd")
        self.assertEqual(
            fa.validate_remote_url("https://cdn.freesound.org/previews/1/1.mp3"),
            "https://cdn.freesound.org/previews/1/1.mp3",
        )

    def test_cross_origin_redirect_strips_authorization_header(self):
        handler = fa.SafeRedirectHandler()
        orig_req = urllib.request.Request(
            "https://freesound.org/apiv2/sounds/19292/download/",
            headers={"Authorization": "Bearer secret-token", "User-Agent": "test"},
        )
        new_req = handler.redirect_request(
            orig_req,
            fp=None,
            code=302,
            msg="Found",
            headers={},
            newurl="https://cdn.example.org/files/19292.wav",
        )
        self.assertNotIn("Authorization", new_req.headers)
        self.assertNotIn("Authorization", new_req.unredirected_hdrs)


class TestCreditsAndDownloads(unittest.TestCase):
    def test_detect_credits_path_uses_unity_streaming_assets(self):
        with tempfile.TemporaryDirectory() as tmp:
            unity = Path(tmp) / "MyGame"
            sfx_dir = unity / "Assets" / "Audio" / "SFX"
            sfx_dir.mkdir(parents=True)
            (unity / "ProjectSettings").mkdir()
            (unity / "ProjectSettings" / "ProjectVersion.txt").write_text("m_EditorVersion: 6000.3", encoding="utf-8")
            credits = fa.detect_credits_path(sfx_dir)
            self.assertEqual(credits, unity / "Assets" / "StreamingAssets" / "AudioCredits.txt")

    def test_append_credit_sanitizes_pipes_and_deduplicates(self):
        with tempfile.TemporaryDirectory() as tmp:
            credits = Path(tmp) / "AudioCredits.txt"
            fa.append_credit(
                credits,
                filename="step_01.mp3",
                title="footstep | wood\nline2",
                author="martian | studio",
                source_url="https://freesound.org/people/martian/sounds/19292",
                license_code="CC0 1.0",
                edits="Preview MP3",
            )
            fa.append_credit(
                credits,
                filename="step_01.mp3",
                title="footstep | wood\nline2",
                author="martian | studio",
                source_url="https://freesound.org/people/martian/sounds/19292",
                license_code="CC0 1.0",
                edits="Preview MP3",
            )
            lines = [ln for ln in credits.read_text(encoding="utf-8").splitlines() if ln and not ln.startswith("#")]
            self.assertEqual(len(lines), 1)
            self.assertEqual(lines[0].count("|"), 4)
            self.assertNotIn("\n", lines[0])

    def test_download_rejects_html_and_oversize_and_lossy_when_lossless_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "out"
            item = fa.parse_openverse_results(
                SAMPLE_OPENVERSE_RESPONSE,
                allow_cc_by=False,
                min_duration=None,
                max_duration=None,
                lossless_only=False,
                has_oauth=False,
            )[0]

            with self.assertRaises(ValueError):
                fa.download_item(
                    item,
                    out_dir=out_dir,
                    lossless_only=True,
                    fetch_bytes=lambda url, headers, max_bytes: (b"ID3...", "audio/mpeg"),
                )

            with self.assertRaises(ValueError):
                fa.download_item(
                    item,
                    out_dir=out_dir,
                    lossless_only=False,
                    fetch_bytes=lambda url, headers, max_bytes: (b"<html>err</html>", "text/html"),
                )

            with self.assertRaises(ValueError):
                fa.download_item(
                    item,
                    out_dir=out_dir,
                    lossless_only=False,
                    max_bytes=4,
                    fetch_bytes=lambda url, headers, max_bytes: (_raise_size()),
                )

    def test_download_preview_warns_honestly_and_writes_credits(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "sfx"
            item = fa.parse_openverse_results(
                SAMPLE_OPENVERSE_RESPONSE,
                allow_cc_by=False,
                min_duration=None,
                max_duration=None,
                lossless_only=False,
                has_oauth=False,
            )[0]
            result = fa.download_item(
                item,
                out_dir=out_dir,
                name="wood step",
                lossless_only=False,
                fetch_bytes=lambda url, headers, max_bytes: (b"ID3FAKEAUDIO", "audio/mpeg"),
            )
            saved = Path(result["path"])
            self.assertTrue(saved.is_file())
            self.assertEqual(saved.name, "wood_step.mp3")
            self.assertTrue(result["is_preview"])
            self.assertIn("preview", result["quality_warning"].lower())
            credits_text = Path(result["credits_path"]).read_text(encoding="utf-8")
            self.assertIn("CC0 1.0", credits_text)
            self.assertIn("wood_step.mp3", credits_text)

    def test_download_original_uses_bearer_token_without_leaking_secret(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "sfx"
            captured = {}

            def fake_fetch(url, headers, max_bytes):
                captured["url"] = url
                captured["headers"] = dict(headers)
                return b"RIFF0000WAVEfmt ", "audio/wav"

            item = fa.parse_openverse_results(
                SAMPLE_OPENVERSE_RESPONSE,
                allow_cc_by=False,
                min_duration=None,
                max_duration=None,
                lossless_only=True,
                has_oauth=True,
            )[0]
            secret = "top-secret-oauth-token-123"
            result = fa.download_item(
                item,
                out_dir=out_dir,
                oauth_token=secret,
                lossless_only=True,
                fetch_bytes=fake_fetch,
            )
            self.assertEqual(captured["url"], "https://freesound.org/apiv2/sounds/19292/download/")
            self.assertEqual(captured["headers"]["Authorization"], f"Bearer {secret}")
            self.assertFalse(result["is_preview"])
            self.assertEqual(result["quality_warning"], "")
            self.assertNotIn(secret, json.dumps(result))
            self.assertNotIn(secret, Path(result["credits_path"]).read_text(encoding="utf-8"))

    def test_copy_local_file_records_license_and_credits(self):
        with tempfile.TemporaryDirectory() as tmp:
            src_dir = Path(tmp) / "SonnissGDC"
            src_dir.mkdir()
            src = src_dir / "rain_loop.wav"
            src.write_bytes(b"RIFFWAVE")
            out_dir = Path(tmp) / "project" / "Assets" / "Audio"
            (Path(tmp) / "project" / "ProjectSettings").mkdir(parents=True)
            (Path(tmp) / "project" / "ProjectSettings" / "ProjectVersion.txt").write_text("6000.3", encoding="utf-8")

            res = fa.import_local_file(
                src,
                out_dir=out_dir,
                name="rain_loop",
                license_label="Sonniss GDC",
                author="Sonniss Contributor",
                source_url="https://gdc.sonniss.com/",
                edits="Imported unchanged",
            )
            self.assertTrue(Path(res["path"]).is_file())
            self.assertFalse(res["is_preview"])
            credits_text = Path(res["credits_path"]).read_text(encoding="utf-8")
            self.assertIn("Sonniss GDC", credits_text)
            self.assertIn("rain_loop.wav", credits_text)

    def test_cli_search_openverse_json_mode(self):
        stdout = io.StringIO()
        with mock.patch.object(fa, "http_get_json", return_value=SAMPLE_OPENVERSE_RESPONSE):
            with mock.patch.object(sys, "stdout", stdout):
                rc = fa.main(["search", "footstep", "--backend", "openverse", "--json"])
        self.assertEqual(rc, 0)
        payload = json.loads(stdout.getvalue())
        self.assertEqual(payload["backend"], "openverse")
        self.assertEqual(len(payload["results"]), 1)
        self.assertEqual(payload["results"][0]["license"], "CC0 1.0")


def _raise_size():
    raise ValueError("Download exceeds max size limit")


if __name__ == "__main__":
    unittest.main()
