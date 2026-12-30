"""Find and download real recorded SFX (zero synthesis) with strict license checks.

Backends:
  - openverse: keyless REST search (Freesound, Wikimedia Commons, Jamendo)
  - freesound: official API v2 (FREESOUND_API_KEY for search/previews;
               FREESOUND_OAUTH_TOKEN for lossless original WAV/AIFF/FLAC downloads)
  - local:     offline search/import from downloaded packs (Sonniss GDC, purchased WAVs)

All downloaded or imported clips are recorded in AudioCredits.txt (TASL format).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any, Callable

OPENVERSE_API = "https://api.openverse.org/v1/audio/"
FREESOUND_API = "https://freesound.org/apiv2/"
FREESOUND_FIELDS = "id,name,username,license,duration,type,filesize,url,download,previews"

LOSSLESS_EXTS = {"wav", "aiff", "aif", "flac"}
LOSSY_EXTS = {"mp3", "ogg", "m4a", "opus"}
AUDIO_EXTS = LOSSLESS_EXTS | LOSSY_EXTS
DEFAULT_MAX_BYTES = 100 * 1024 * 1024
USER_AGENT = "UnityArtVault-fetch-audio/1.0"

FetchBytesFn = Callable[[str, dict[str, str], int], tuple[bytes, str]]


class SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Strip Authorization header whenever a redirect crosses origins."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        new_req = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new_req is None:
            return None
        old_origin = urllib.parse.urlsplit(req.full_url)[:2]
        new_origin = urllib.parse.urlsplit(new_req.full_url)[:2]
        if old_origin != new_origin:
            for header_name in ("Authorization", "authorization"):
                new_req.headers.pop(header_name, None)
                new_req.unredirected_hdrs.pop(header_name, None)
        return new_req


def _sanitize_field(value: Any) -> str:
    text = str(value or "")
    text = text.replace("|", "/")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def validate_remote_url(url: str) -> str:
    parsed = urllib.parse.urlsplit((url or "").strip())
    if parsed.scheme.lower() != "https" or not parsed.netloc:
        raise ValueError(f"Only https:// URLs are allowed, got: {url!r}")
    return url.strip()


def build_safe_filename(raw_stem: str, ext: str) -> str:
    ext_clean = ext.strip().lower().lstrip(".")
    if ext_clean not in AUDIO_EXTS:
        raise ValueError(f"Unsupported audio extension: {ext!r}")
    stem = (raw_stem or "sound").replace("\\", "/")
    stem = stem.split("/")[-1]
    stem = re.sub(r"\s+", "_", stem.strip())
    stem = re.sub(r"[^A-Za-z0-9._-]+", "_", stem)
    stem = stem.replace("..", "_").strip("._-")
    if not stem:
        stem = "sound"
    stem = stem[:80]
    return f"{stem}.{ext_clean}"


def classify_license(raw_license: str | None, version: str | None = None) -> dict[str, Any]:
    text = (raw_license or "").strip().lower()
    ver = (version or "").strip()
    if not text:
        return {"code": "UNKNOWN", "family": "blocked", "attribution_required": True}

    if any(tok in text for tok in ("sampling+", "sampling plus", "remarc", "noncommercial", "non-commercial", "by-nc", "nc-", "/nc")):
        return {"code": raw_license.strip(), "family": "blocked", "attribution_required": True}
    if any(tok in text for tok in ("sharealike", "share-alike", "by-sa", "/sa")):
        return {"code": raw_license.strip(), "family": "blocked", "attribution_required": True}
    if any(tok in text for tok in ("noderivs", "no-derivs", "by-nd", "/nd")):
        return {"code": raw_license.strip(), "family": "blocked", "attribution_required": True}

    if text in ("cc0", "cc0 1.0", "public domain", "pdm") or "publicdomain/zero" in text:
        return {"code": "CC0 1.0", "family": "cc0", "attribution_required": False}

    ver_match = re.search(r"(\d+\.\d+)", text)
    found_ver = ver or (ver_match.group(1) if ver_match else "4.0")
    if (
        text == "by"
        or text.startswith("cc by")
        or text.startswith("by ")
        or "creativecommons.org/licenses/by/" in text
        or ("attribution" in text and "non" not in text and "share" not in text)
    ):
        return {"code": f"CC BY {found_ver}", "family": "cc_by", "attribution_required": True}

    return {"code": raw_license.strip(), "family": "blocked", "attribution_required": True}


def is_license_allowed(license_info: dict[str, Any], allow_cc_by: bool = False) -> bool:
    family = license_info.get("family")
    if family == "cc0":
        return True
    if family == "cc_by":
        return bool(allow_cc_by)
    return False


def _passes_duration(duration_sec: float | None, min_duration: float | None, max_duration: float | None) -> bool:
    if duration_sec is None:
        return min_duration is None and max_duration is None
    if min_duration is not None and duration_sec < min_duration:
        return False
    if max_duration is not None and duration_sec > max_duration:
        return False
    return True


def _pick_openverse_item(raw: dict[str, Any], *, allow_cc_by: bool, min_duration: float | None, max_duration: float | None, lossless_only: bool, has_oauth: bool) -> dict[str, Any] | None:
    lic = classify_license(raw.get("license"), raw.get("license_version"))
    if not is_license_allowed(lic, allow_cc_by=allow_cc_by):
        return None

    dur_ms = raw.get("duration")
    duration_sec = round(float(dur_ms) / 1000.0, 3) if isinstance(dur_ms, (int, float)) else None
    if not _passes_duration(duration_sec, min_duration, max_duration):
        return None

    preview_url = (raw.get("url") or "").strip()
    preview_ext = (raw.get("filetype") or Path(urllib.parse.urlsplit(preview_url).path).suffix.lstrip(".")).lower()
    if not preview_url:
        return None

    orig_url = ""
    orig_ext = ""
    for alt in raw.get("alt_files") or []:
        alt_ext = (alt.get("filetype") or "").lower()
        alt_url = (alt.get("url") or "").strip()
        if alt_ext in LOSSLESS_EXTS and alt_url:
            orig_url = alt_url
            orig_ext = alt_ext
            break

    direct_lossless = preview_ext in LOSSLESS_EXTS and "cdn.freesound.org/previews/" not in preview_url
    use_oauth_original = bool(orig_url and has_oauth)

    if use_oauth_original:
        selected_url, selected_ext, is_preview, requires_oauth = orig_url, orig_ext, False, True
    elif direct_lossless:
        selected_url, selected_ext, is_preview, requires_oauth = preview_url, preview_ext, False, False
    else:
        selected_url, selected_ext, is_preview, requires_oauth = preview_url, preview_ext or "mp3", True, False

    if lossless_only and is_preview:
        return None

    return {
        "backend": "openverse",
        "id": str(raw.get("id") or ""),
        "title": _sanitize_field(raw.get("title") or "Untitled"),
        "author": _sanitize_field(raw.get("creator") or "Unknown"),
        "source": _sanitize_field(raw.get("source") or raw.get("provider") or "openverse"),
        "source_url": str(raw.get("foreign_landing_url") or raw.get("detail_url") or "").strip(),
        "license": lic["code"],
        "attribution_required": lic["attribution_required"],
        "duration_sec": duration_sec,
        "download_url": selected_url,
        "filetype": selected_ext,
        "is_preview": is_preview,
        "requires_oauth": requires_oauth,
        "original_url": orig_url,
        "original_filetype": orig_ext,
    }


def parse_openverse_results(
    payload: dict[str, Any],
    *,
    allow_cc_by: bool = False,
    min_duration: float | None = None,
    max_duration: float | None = None,
    lossless_only: bool = False,
    has_oauth: bool = False,
) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for raw in payload.get("results") or []:
        parsed = _pick_openverse_item(
            raw,
            allow_cc_by=allow_cc_by,
            min_duration=min_duration,
            max_duration=max_duration,
            lossless_only=lossless_only,
            has_oauth=has_oauth,
        )
        if parsed is not None:
            items.append(parsed)
    return items


def _pick_freesound_item(raw: dict[str, Any], *, allow_cc_by: bool, min_duration: float | None, max_duration: float | None, lossless_only: bool, has_oauth: bool) -> dict[str, Any] | None:
    lic = classify_license(raw.get("license"))
    if not is_license_allowed(lic, allow_cc_by=allow_cc_by):
        return None

    dur_val = raw.get("duration")
    duration_sec = round(float(dur_val), 3) if isinstance(dur_val, (int, float)) else None
    if not _passes_duration(duration_sec, min_duration, max_duration):
        return None

    orig_url = (raw.get("download") or "").strip()
    orig_ext = (raw.get("type") or "").strip().lower()
    previews = raw.get("previews") or {}
    preview_url = (previews.get("preview-hq-mp3") or previews.get("preview-hq-ogg") or previews.get("preview-lq-mp3") or "").strip()
    preview_ext = Path(urllib.parse.urlsplit(preview_url).path).suffix.lstrip(".").lower() or "mp3"

    use_oauth_original = bool(has_oauth and orig_url)
    if use_oauth_original:
        selected_url, selected_ext, is_preview, requires_oauth = orig_url, (orig_ext or "wav"), False, True
    elif preview_url:
        selected_url, selected_ext, is_preview, requires_oauth = preview_url, preview_ext, True, False
    else:
        return None

    if lossless_only and (is_preview or selected_ext not in LOSSLESS_EXTS):
        return None

    return {
        "backend": "freesound",
        "id": str(raw.get("id") or ""),
        "title": _sanitize_field(raw.get("name") or "Untitled"),
        "author": _sanitize_field(raw.get("username") or "Unknown"),
        "source": "freesound",
        "source_url": str(raw.get("url") or "").strip(),
        "license": lic["code"],
        "attribution_required": lic["attribution_required"],
        "duration_sec": duration_sec,
        "download_url": selected_url,
        "filetype": selected_ext,
        "is_preview": is_preview,
        "requires_oauth": requires_oauth,
        "original_url": orig_url,
        "original_filetype": orig_ext,
    }


def parse_freesound_results(
    payload: dict[str, Any],
    *,
    allow_cc_by: bool = False,
    min_duration: float | None = None,
    max_duration: float | None = None,
    lossless_only: bool = False,
    has_oauth: bool = False,
) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for raw in payload.get("results") or []:
        parsed = _pick_freesound_item(
            raw,
            allow_cc_by=allow_cc_by,
            min_duration=min_duration,
            max_duration=max_duration,
            lossless_only=lossless_only,
            has_oauth=has_oauth,
        )
        if parsed is not None:
            items.append(parsed)
    return items


def search_local_dirs(
    query: str,
    local_dirs: list[Path],
    *,
    lossless_only: bool = False,
    limit: int = 10,
) -> list[dict[str, Any]]:
    tokens = [t.lower() for t in re.split(r"\s+", (query or "").strip()) if t]
    matches: list[tuple[int, int, str, dict[str, Any]]] = []
    for raw_dir in local_dirs:
        root = Path(raw_dir).resolve()
        if not root.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = sorted(d for d in dirnames if not d.startswith("."))
            cur = Path(dirpath)
            for fname in sorted(filenames):
                fpath = cur / fname
                if fpath.is_symlink():
                    continue
                try:
                    resolved = fpath.resolve()
                    resolved.relative_to(root)
                except ValueError:
                    continue
                ext = fpath.suffix.lower().lstrip(".")
                if ext not in AUDIO_EXTS:
                    continue
                if lossless_only and ext not in LOSSLESS_EXTS:
                    continue
                rel_text = str(fpath.relative_to(root)).lower()
                stem_text = fpath.stem.lower()
                if tokens and not all(tok in rel_text for tok in tokens):
                    continue
                is_lossless = ext in LOSSLESS_EXTS
                stem_hits = sum(1 for tok in tokens if tok in stem_text)
                matches.append(
                    (
                        0 if is_lossless else 1,
                        -stem_hits,
                        str(fpath),
                        {
                            "backend": "local",
                            "id": str(fpath),
                            "title": _sanitize_field(fpath.name),
                            "author": "local-library",
                            "source": str(root.name),
                            "source_url": str(fpath),
                            "license": "VERIFY_LOCAL_PACK_LICENSE",
                            "attribution_required": False,
                            "duration_sec": None,
                            "download_url": str(fpath),
                            "filetype": ext,
                            "is_preview": not is_lossless,
                            "requires_oauth": False,
                            "original_url": str(fpath),
                            "original_filetype": ext if is_lossless else "",
                        },
                    )
                )
    matches.sort(key=lambda row: row[:3])
    return [row[3] for row in matches[:limit]]


def _build_opener() -> urllib.request.OpenerDirector:
    return urllib.request.build_opener(SafeRedirectHandler())


def http_get_json(url: str, headers: dict[str, str] | None = None, timeout: int = 20) -> dict[str, Any]:
    safe_url = validate_remote_url(url)
    req_headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(safe_url, headers=req_headers)
    opener = _build_opener()
    with opener.open(req, timeout=timeout) as resp:
        raw = resp.read(10 * 1024 * 1024)
    return json.loads(raw.decode("utf-8"))


def http_get_bytes(url: str, headers: dict[str, str] | None = None, max_bytes: int = DEFAULT_MAX_BYTES, timeout: int = 30) -> tuple[bytes, str]:
    safe_url = validate_remote_url(url)
    req_headers = {"User-Agent": USER_AGENT}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(safe_url, headers=req_headers)
    opener = _build_opener()
    with opener.open(req, timeout=timeout) as resp:
        content_type = (resp.headers.get("Content-Type") or "").split(";")[0].strip().lower()
        length_hdr = resp.headers.get("Content-Length")
        if length_hdr and length_hdr.isdigit() and int(length_hdr) > max_bytes:
            raise ValueError(f"Download exceeds max size limit ({length_hdr} > {max_bytes} bytes)")
        chunks: list[bytes] = []
        total = 0
        while True:
            chunk = resp.read(65536)
            if not chunk:
                break
            total += len(chunk)
            if total > max_bytes:
                raise ValueError(f"Download exceeds max size limit (> {max_bytes} bytes)")
            chunks.append(chunk)
    return b"".join(chunks), content_type


def detect_credits_path(out_dir: Path) -> Path:
    resolved = out_dir.resolve()
    for candidate in (resolved, *resolved.parents):
        if candidate.name == "Assets":
            unity_root = candidate.parent
            if (unity_root / "ProjectSettings" / "ProjectVersion.txt").is_file():
                return candidate / "StreamingAssets" / "AudioCredits.txt"
    return resolved / "AudioCredits.txt"


def append_credit(
    credits_path: Path,
    *,
    filename: str,
    title: str,
    author: str,
    source_url: str,
    license_code: str,
    edits: str,
) -> None:
    credits_path.parent.mkdir(parents=True, exist_ok=True)
    safe_file = _sanitize_field(filename)
    safe_title = _sanitize_field(title)
    col_title = safe_file if safe_title.lower() == safe_file.lower() else f"{safe_file} ({safe_title})"
    row = " | ".join(
        [
            col_title,
            _sanitize_field(author) or "Unknown",
            _sanitize_field(source_url) or "local",
            _sanitize_field(license_code) or "UNKNOWN",
            _sanitize_field(edits) or "None",
        ]
    )

    existing = credits_path.read_text(encoding="utf-8") if credits_path.is_file() else ""
    dedupe_key = (safe_file.lower(), _sanitize_field(source_url).lower())
    for line in existing.splitlines():
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) >= 3:
            existing_file = parts[0].split(" (")[0].strip().lower()
            if (existing_file, parts[2].lower()) == dedupe_key:
                return

    header = (
        "# Audio Credits (Title | Author | Source URL | License | Edits)\n"
        "# Generated/updated by _tools/fetch_audio.py\n"
    )
    with credits_path.open("a", encoding="utf-8") as fh:
        if not existing:
            fh.write(header)
        elif not existing.endswith("\n"):
            fh.write("\n")
        fh.write(row + "\n")


def _atomic_write_bytes(target: Path, data: bytes, overwrite: bool) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.is_symlink():
        raise ValueError(f"Refusing to write through symlink: {target}")
    if target.exists() and not overwrite:
        raise FileExistsError(f"File already exists (pass --overwrite to replace): {target}")
    fd, tmp_name = tempfile.mkstemp(dir=str(target.parent), prefix=".tmp_audio_")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        os.replace(tmp_name, target)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def download_item(
    item: dict[str, Any],
    *,
    out_dir: Path,
    name: str | None = None,
    oauth_token: str | None = None,
    lossless_only: bool = False,
    overwrite: bool = False,
    credits_path: Path | None = None,
    edits: str | None = None,
    max_bytes: int = DEFAULT_MAX_BYTES,
    fetch_bytes: FetchBytesFn = http_get_bytes,
) -> dict[str, Any]:
    url = validate_remote_url(item["download_url"])
    ext = (item.get("filetype") or "mp3").lower().lstrip(".")
    is_preview = bool(item.get("is_preview", True))

    if lossless_only and (is_preview or ext not in LOSSLESS_EXTS):
        raise ValueError(
            "Lossless-only mode rejected lossy preview. Set FREESOUND_OAUTH_TOKEN for Freesound originals "
            "or use --local-dir / --local-file with Sonniss GDC or purchased WAV packs."
        )

    headers: dict[str, str] = {}
    if item.get("requires_oauth"):
        if not oauth_token:
            raise ValueError("Original download requires FREESOUND_OAUTH_TOKEN.")
        headers["Authorization"] = f"Bearer {oauth_token}"

    data, content_type = fetch_bytes(url, headers, max_bytes)
    if not data:
        raise ValueError("Downloaded audio payload is empty.")
    if content_type in {"text/html", "application/json", "text/plain", "application/xml"}:
        raise ValueError(f"Unexpected non-audio Content-Type: {content_type}")

    raw_stem = name or Path(item.get("title") or "sound").stem
    filename = build_safe_filename(raw_stem, ext)
    dest = out_dir.resolve() / filename
    _atomic_write_bytes(dest, data, overwrite=overwrite)

    warning = ""
    if is_preview or ext in LOSSY_EXTS:
        warning = (
            f"Downloaded real {ext.upper()} preview (not lossless WAV). "
            "Replace with an original WAV/AIFF before shipping if project policy requires lossless sources."
        )
    ledger_path = credits_path.resolve() if credits_path else detect_credits_path(out_dir)
    edits_note = edits or (
        f"Preview {ext.upper()} via {item['backend']} (replace with lossless WAV before ship)"
        if warning
        else f"Imported lossless {ext.upper()} via {item['backend']}"
    )
    append_credit(
        ledger_path,
        filename=filename,
        title=item.get("title") or filename,
        author=item.get("author") or "Unknown",
        source_url=item.get("source_url") or url,
        license_code=item.get("license") or "UNKNOWN",
        edits=edits_note,
    )
    return {
        "status": "ok",
        "path": str(dest),
        "bytes": len(data),
        "filetype": ext,
        "is_preview": is_preview,
        "quality_warning": warning,
        "license": item.get("license"),
        "attribution_required": bool(item.get("attribution_required")),
        "source_url": item.get("source_url"),
        "credits_path": str(ledger_path),
    }


def import_local_file(
    src_file: Path,
    *,
    out_dir: Path,
    name: str | None = None,
    license_label: str,
    author: str,
    source_url: str,
    edits: str | None = None,
    overwrite: bool = False,
    credits_path: Path | None = None,
) -> dict[str, Any]:
    src = src_file.resolve()
    if src.is_symlink() or not src.is_file():
        raise ValueError(f"Expected a regular local audio file: {src_file}")
    ext = src.suffix.lower().lstrip(".")
    if ext not in AUDIO_EXTS:
        raise ValueError(f"Unsupported audio extension: {src.suffix}")
    filename = build_safe_filename(name or src.stem, ext)
    dest = out_dir.resolve() / filename
    _atomic_write_bytes(dest, src.read_bytes(), overwrite=overwrite)
    is_lossy = ext in LOSSY_EXTS
    warning = (
        f"Imported lossy {ext.upper()} source. Prefer lossless WAV/AIFF when available."
        if is_lossy
        else ""
    )
    ledger_path = credits_path.resolve() if credits_path else detect_credits_path(out_dir)
    append_credit(
        ledger_path,
        filename=filename,
        title=src.name,
        author=author,
        source_url=source_url,
        license_code=license_label,
        edits=edits or "Imported from local archive",
    )
    return {
        "status": "ok",
        "path": str(dest),
        "bytes": dest.stat().st_size,
        "filetype": ext,
        "is_preview": is_lossy,
        "quality_warning": warning,
        "license": license_label,
        "attribution_required": "cc by" in license_label.lower(),
        "source_url": source_url,
        "credits_path": str(ledger_path),
    }


def search_openverse(
    query: str,
    *,
    source: str | None,
    allow_cc_by: bool,
    min_duration: float | None,
    max_duration: float | None,
    lossless_only: bool,
    limit: int,
    has_oauth: bool,
    timeout: int,
) -> list[dict[str, Any]]:
    params = {
        "q": query,
        "license": "cc0,by" if allow_cc_by else "cc0",
        "page_size": str(min(max(limit * 2, 10), 50)),
    }
    if source:
        params["source"] = source
    url = f"{OPENVERSE_API}?{urllib.parse.urlencode(params)}"
    payload = http_get_json(url, timeout=timeout)
    items = parse_openverse_results(
        payload,
        allow_cc_by=allow_cc_by,
        min_duration=min_duration,
        max_duration=max_duration,
        lossless_only=lossless_only,
        has_oauth=has_oauth,
    )
    return items[:limit]


def search_freesound(
    query: str,
    *,
    api_key: str,
    allow_cc_by: bool,
    min_duration: float | None,
    max_duration: float | None,
    lossless_only: bool,
    limit: int,
    has_oauth: bool,
    timeout: int,
) -> list[dict[str, Any]]:
    if not api_key:
        raise ValueError("FREESOUND_API_KEY is required for --backend freesound.")
    lic_filter = '(license:"Creative Commons 0" OR license:"Attribution")' if allow_cc_by else 'license:"Creative Commons 0"'
    filters = [lic_filter]
    if min_duration is not None or max_duration is not None:
        lo = min_duration if min_duration is not None else 0
        hi = max_duration if max_duration is not None else "*"
        filters.append(f"duration:[{lo} TO {hi}]")
    params = {
        "query": query,
        "filter": " ".join(filters),
        "fields": FREESOUND_FIELDS,
        "page_size": str(min(max(limit * 2, 10), 50)),
    }
    url = f"{FREESOUND_API}search/text/?{urllib.parse.urlencode(params)}"
    payload = http_get_json(url, headers={"Authorization": f"Token {api_key}"}, timeout=timeout)
    items = parse_freesound_results(
        payload,
        allow_cc_by=allow_cc_by,
        min_duration=min_duration,
        max_duration=max_duration,
        lossless_only=lossless_only,
        has_oauth=has_oauth,
    )
    return items[:limit]


def fetch_item_by_id(
    item_id: str,
    *,
    backend: str,
    allow_cc_by: bool,
    lossless_only: bool,
    api_key: str,
    oauth_token: str,
    timeout: int,
) -> dict[str, Any]:
    safe_id = urllib.parse.quote(item_id.strip(), safe="")
    if not safe_id:
        raise ValueError("Empty item ID.")
    if backend == "openverse":
        raw = http_get_json(f"{OPENVERSE_API}{safe_id}/", timeout=timeout)
        item = _pick_openverse_item(
            raw,
            allow_cc_by=allow_cc_by,
            min_duration=None,
            max_duration=None,
            lossless_only=False,
            has_oauth=bool(oauth_token),
        )
    elif backend == "freesound":
        if not api_key and not oauth_token:
            raise ValueError("FREESOUND_API_KEY or FREESOUND_OAUTH_TOKEN is required for --backend freesound.")
        headers = {"Authorization": f"Bearer {oauth_token}"} if oauth_token else {"Authorization": f"Token {api_key}"}
        params = urllib.parse.urlencode({"fields": FREESOUND_FIELDS})
        raw = http_get_json(f"{FREESOUND_API}sounds/{safe_id}/?{params}", headers=headers, timeout=timeout)
        item = _pick_freesound_item(
            raw,
            allow_cc_by=allow_cc_by,
            min_duration=None,
            max_duration=None,
            lossless_only=False,
            has_oauth=bool(oauth_token),
        )
    else:
        raise ValueError(f"Unsupported remote backend: {backend}")

    if item is None:
        raise ValueError("Item license is blocked (default: CC0 only; pass --allow-cc-by for CC BY).")
    if lossless_only and (item["is_preview"] or item["filetype"] not in LOSSLESS_EXTS):
        raise ValueError(
            "Lossless-only mode rejected lossy preview. Set FREESOUND_OAUTH_TOKEN or use a local WAV archive."
        )
    return item


def _print_search_text(backend: str, results: list[dict[str, Any]]) -> None:
    if not results:
        print(f"No matching allowed real recordings found (backend={backend}). Never substitute procedural synthesis.")
        return
    print(f"Backend: {backend} | Results: {len(results)}")
    for idx, item in enumerate(results, 1):
        tag = "PREVIEW" if item["is_preview"] else "LOSSLESS"
        dur = f"{item['duration_sec']}s" if item["duration_sec"] is not None else "n/a"
        print(f"{idx}. [{tag} {item['filetype'].upper()}] {item['title']} | {item['license']} | {dur} | id={item['id']}")
        print(f"   by {item['author']} | {item['source_url']}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p_search = sub.add_parser("search", help="Search real recorded SFX (CC0 by default).")
    p_search.add_argument("query")
    p_search.add_argument("--backend", choices=("auto", "openverse", "freesound", "local"), default="auto")
    p_search.add_argument("--local-dir", action="append", type=Path, default=[])
    p_search.add_argument("--source", default="freesound", help="Openverse source filter (default: freesound; '' for all).")
    p_search.add_argument("--allow-cc-by", action="store_true")
    p_search.add_argument("--lossless-only", action="store_true")
    p_search.add_argument("--min-duration", type=float, default=None)
    p_search.add_argument("--max-duration", type=float, default=None)
    p_search.add_argument("--limit", type=int, default=10)
    p_search.add_argument("--timeout", type=int, default=20)
    p_search.add_argument("--json", action="store_true")

    p_dl = sub.add_parser("download", help="Download a cleared remote clip or import a local WAV file.")
    src_group = p_dl.add_mutually_exclusive_group(required=True)
    src_group.add_argument("--id", help="Remote item ID from `search`.")
    src_group.add_argument("--local-file", type=Path, help="Local audio file from Sonniss or purchased pack.")
    p_dl.add_argument("--backend", choices=("openverse", "freesound"), default="openverse")
    p_dl.add_argument("--out-dir", type=Path, required=True)
    p_dl.add_argument("--name", default=None)
    p_dl.add_argument("--allow-cc-by", action="store_true")
    p_dl.add_argument("--lossless-only", action="store_true")
    p_dl.add_argument("--overwrite", action="store_true")
    p_dl.add_argument("--credits", type=Path, default=None)
    p_dl.add_argument("--edits", default=None)
    p_dl.add_argument("--license", dest="license_label", default="Sonniss GDC", help="License label for --local-file.")
    p_dl.add_argument("--author", default="Local Pack", help="Author/vendor for --local-file.")
    p_dl.add_argument("--source-url", default="local", help="Source URL for --local-file.")
    p_dl.add_argument("--max-mb", type=int, default=100)
    p_dl.add_argument("--timeout", type=int, default=30)
    p_dl.add_argument("--json", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    api_key = os.environ.get("FREESOUND_API_KEY", "").strip()
    oauth_token = os.environ.get("FREESOUND_OAUTH_TOKEN", "").strip()

    try:
        if args.command == "search":
            limit = max(1, min(args.limit, 50))
            backend = args.backend
            if backend == "auto":
                if args.local_dir:
                    local_hits = search_local_dirs(args.query, args.local_dir, lossless_only=args.lossless_only, limit=limit)
                    if local_hits:
                        if args.json:
                            print(json.dumps({"backend": "local", "query": args.query, "results": local_hits}, ensure_ascii=False, indent=2))
                        else:
                            _print_search_text("local", local_hits)
                        return 0
                backend = "freesound" if api_key else "openverse"

            if backend == "local":
                results = search_local_dirs(args.query, args.local_dir, lossless_only=args.lossless_only, limit=limit)
            elif backend == "freesound":
                results = search_freesound(
                    args.query,
                    api_key=api_key,
                    allow_cc_by=args.allow_cc_by,
                    min_duration=args.min_duration,
                    max_duration=args.max_duration,
                    lossless_only=args.lossless_only,
                    limit=limit,
                    has_oauth=bool(oauth_token),
                    timeout=args.timeout,
                )
            else:
                results = search_openverse(
                    args.query,
                    source=(args.source or None),
                    allow_cc_by=args.allow_cc_by,
                    min_duration=args.min_duration,
                    max_duration=args.max_duration,
                    lossless_only=args.lossless_only,
                    limit=limit,
                    has_oauth=bool(oauth_token),
                    timeout=args.timeout,
                )
            if args.json:
                print(json.dumps({"backend": backend, "query": args.query, "results": results}, ensure_ascii=False, indent=2))
            else:
                _print_search_text(backend, results)
            return 0

        if args.local_file is not None:
            result = import_local_file(
                args.local_file,
                out_dir=args.out_dir,
                name=args.name,
                license_label=args.license_label,
                author=args.author,
                source_url=args.source_url,
                edits=args.edits,
                overwrite=args.overwrite,
                credits_path=args.credits,
            )
        else:
            item = fetch_item_by_id(
                args.id,
                backend=args.backend,
                allow_cc_by=args.allow_cc_by,
                lossless_only=args.lossless_only,
                api_key=api_key,
                oauth_token=oauth_token,
                timeout=args.timeout,
            )
            max_bytes = max(1, args.max_mb) * 1024 * 1024
            result = download_item(
                item,
                out_dir=args.out_dir,
                name=args.name,
                oauth_token=oauth_token or None,
                lossless_only=args.lossless_only,
                overwrite=args.overwrite,
                credits_path=args.credits,
                edits=args.edits,
                max_bytes=max_bytes,
                fetch_bytes=lambda url, hdrs, cap: http_get_bytes(url, hdrs, max_bytes=cap, timeout=args.timeout),
            )
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print(f"Saved: {result['path']} ({result['bytes']} bytes, {result['license']})")
            print(f"Credits: {result['credits_path']}")
            if result["quality_warning"]:
                print(f"WARNING: {result['quality_warning']}", file=sys.stderr)
        return 0
    except (OSError, ValueError, urllib.error.URLError, json.JSONDecodeError) as exc:
        msg = str(exc)
        for secret in (api_key, oauth_token):
            if secret:
                msg = msg.replace(secret, "[REDACTED]")
        print(f"ERROR: {msg}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
