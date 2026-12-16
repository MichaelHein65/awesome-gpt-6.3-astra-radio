#!/usr/bin/env python3
"""Cut short GIFs for featured README videos.

The still on pbs.twimg.com stays the category-page preview. A GIF is written
only when the author's mp4 can be downloaded. Nothing is invented. The mp4
that was actually cut is stored on the entry as video_url.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))

import build_readme  # noqa: E402
from catalog import (  # noqa: E402
    CATEGORIES,
    ROOT,
    STATUS_PATTERN,
    direct_video_url,
    entries_for_category,
    is_direct_video_url,
    is_video_entry,
    load_entries,
    preview_gif_relative,
    readable_preview_gif,
    write_entries,
)

USER_AGENT = "awesome-gpt-6.3-astra-previews/1.0 (+https://github.com/cnych/awesome-gpt-6.3-astra)"
SIZE_LIMIT = 1_500_000
MIN_BYTES = 8_000
WORKERS = 4
REPORT_PATH = Path("/tmp/featured-gif-report.json")
ATTEMPTS = (
    {"duration": 3.5, "fps": 8, "colors": 256, "dither": "bayer:bayer_scale=3:diff_mode=rectangle"},
    {"duration": 3.5, "fps": 6, "colors": 192, "dither": "bayer:bayer_scale=4:diff_mode=rectangle"},
    {"duration": 3.0, "fps": 6, "colors": 128, "dither": "bayer:bayer_scale=5:diff_mode=rectangle"},
    {"duration": 3.0, "fps": 5, "colors": 96, "dither": "none"},
)


def featured_videos(entries: list[dict]) -> list[dict]:
    seen: set[str] = set()
    chosen: list[dict] = []
    for category_id, _english, _chinese, _group in CATEGORIES:
        cards = build_readme.featured_cards(entries_for_category(entries, category_id))
        for entry in cards:
            if entry["id"] in seen or not is_video_entry(entry):
                continue
            seen.add(entry["id"])
            chosen.append(entry)
    return chosen


def rendition_width(url: str) -> int:
    path = urlsplit(url).path
    marker = "/avc1/"
    if marker not in path:
        return 0
    tail = path.split(marker, 1)[1]
    size = tail.split("/", 1)[0]
    width_text, _sep, _height = size.partition("x")
    if not width_text.isdigit():
        return 0
    return int(width_text)


def url_without_query(url: str) -> str:
    parts = urlsplit(url)
    return urlunsplit((parts.scheme, parts.netloc, parts.path, "", ""))


def fetch_json(url: str) -> dict:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=25) as response:
        payload = json.loads(response.read().decode("utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("tweet payload was not an object")
    return payload


def tweet_payload(entry: dict) -> dict:
    match = STATUS_PATTERN.search(entry.get("url") or "")
    if not match:
        return {}
    handle, status_id = match.group(1), match.group(2)
    urls = (
        f"https://api.fxtwitter.com/status/{status_id}",
        f"https://api.fxtwitter.com/{handle}/status/{status_id}",
    )
    for url in urls:
        for _attempt in range(2):
            try:
                payload = fetch_json(url)
            except urllib.error.HTTPError as error:
                if error.code == 429:
                    time.sleep(2)
                    continue
                break
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError, ValueError):
                time.sleep(1)
                continue
            if payload.get("tweet"):
                return payload
            break
    return {}


def choose_mp4(item: dict) -> str:
    found: list[tuple[int, str]] = []
    formats = list(item.get("formats") or []) + list(item.get("variants") or [])
    for fmt in formats:
        if not isinstance(fmt, dict):
            continue
        url = (fmt.get("url") or "").strip()
        if not is_direct_video_url(url):
            continue
        found.append((rendition_width(url), url))
    if not found:
        fallback = (item.get("url") or "").strip()
        return fallback if is_direct_video_url(fallback) else ""
    usable = [pair for pair in found if pair[0] >= 320] or found
    usable.sort(key=lambda pair: (abs((pair[0] or 640) - 640), pair[0] or 10_000))
    return usable[0][1]


def matching_video(payload: dict, preview: str) -> dict:
    media = (payload.get("tweet") or {}).get("media") or {}
    items = media.get("all") or media.get("videos") or []
    videos = [item for item in items if isinstance(item, dict) and choose_mp4(item)]
    if not videos:
        return {}
    preview_path = urlsplit(preview).path
    for item in videos:
        thumb_path = urlsplit(item.get("thumbnail_url") or "").path
        if thumb_path and thumb_path == preview_path:
            return item
    return videos[0]


def resolve_source(entry: dict) -> str:
    preview = (entry.get("preview") or "").strip()
    existing = direct_video_url(entry)
    if existing and 320 <= rendition_width(existing) <= 960:
        return existing
    item = matching_video(tweet_payload(entry), preview)
    chosen = choose_mp4(item) if item else ""
    if chosen:
        return chosen
    if existing:
        return existing
    if is_direct_video_url(preview):
        return preview
    return ""


def run_ffmpeg(source: str, destination: Path, attempt: dict) -> None:
    graph = (
        f"[0:v]fps={attempt['fps']},scale=320:-1:flags=lanczos,format=rgb24,split[a][b];"
        f"[a]palettegen=stats_mode=diff:max_colors={attempt['colors']}[p];"
        f"[b][p]paletteuse=dither={attempt['dither']}"
    )
    command = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-threads",
        "1",
        "-ss",
        "0",
        "-t",
        str(attempt["duration"]),
        "-i",
        source,
        "-an",
        "-filter_complex",
        graph,
        "-loop",
        "0",
        str(destination),
    ]
    completed = subprocess.run(command, capture_output=True, timeout=75, check=False)
    if completed.returncode != 0 or not destination.is_file():
        detail = (completed.stderr or b"").decode("utf-8", "replace")[-300:]
        raise subprocess.CalledProcessError(completed.returncode, command, stderr=detail)


def optimize_gif(path: Path) -> None:
    gifsicle = shutil.which("gifsicle")
    if not gifsicle:
        return
    optimized = path.with_suffix(".opt.gif")
    completed = subprocess.run(
        [gifsicle, "-O3", str(path), "-o", str(optimized)],
        capture_output=True,
        timeout=30,
        check=False,
    )
    if completed.returncode == 0 and optimized.is_file() and optimized.stat().st_size > 0:
        optimized.replace(path)
        return
    if optimized.exists():
        optimized.unlink()


def gif_duration(path: Path) -> float:
    completed = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "csv=p=0",
            str(path),
        ],
        capture_output=True,
        text=True,
        timeout=20,
        check=False,
    )
    try:
        return float((completed.stdout or "0").strip() or 0)
    except ValueError:
        return 0.0


def gif_is_usable(path: Path) -> tuple[bool, str]:
    if not path.is_file():
        return False, "missing file"
    size = path.stat().st_size
    header = path.read_bytes()[:6]
    if header not in (b"GIF87a", b"GIF89a"):
        return False, "not a gif"
    if size < MIN_BYTES:
        return False, f"too small ({size} bytes)"
    if size > SIZE_LIMIT:
        return False, f"over 1.5 MB ({size} bytes)"
    duration = gif_duration(path)
    if duration <= 0.2 or duration > 4.5:
        return False, f"duration {duration:.2f}s"
    return True, f"{size} bytes, {duration:.2f}s"


def encode_gif(source: str, destination: Path) -> tuple[bool, str]:
    destination.parent.mkdir(parents=True, exist_ok=True)
    partial = destination.with_suffix(".part.gif")
    last_detail = "encoder did not run"
    try:
        for attempt in ATTEMPTS:
            try:
                run_ffmpeg(source, partial, attempt)
                optimize_gif(partial)
                usable, detail = gif_is_usable(partial)
                last_detail = detail
                if usable:
                    partial.replace(destination)
                    return True, detail
            except (subprocess.SubprocessError, OSError) as error:
                last_detail = str(getattr(error, "stderr", "") or error)[:240]
            finally:
                if partial.exists():
                    partial.unlink()
    finally:
        if partial.exists():
            partial.unlink()
    if destination.exists() and not gif_is_usable(destination)[0]:
        destination.unlink()
    return False, last_detail


def already_ready(entry: dict) -> bool:
    relative = readable_preview_gif(entry)
    if not relative or not is_direct_video_url(entry.get("video_url") or ""):
        return False
    size = (ROOT / relative).stat().st_size
    return MIN_BYTES <= size <= SIZE_LIMIT


def source_candidates(url: str) -> list[str]:
    stripped = url_without_query(url)
    if stripped.startswith("https://") and stripped != url:
        return [stripped, url]
    return [url]


def build_one(entry: dict) -> dict:
    entry_id = entry["id"]
    result = {
        "id": entry_id,
        "status": "still",
        "video_url": "",
        "preview_gif": "",
        "bytes": 0,
        "detail": "",
    }
    relative = preview_gif_relative(entry_id)
    if not relative:
        result["detail"] = "id cannot be a file name"
        return result
    if already_ready(entry):
        size = (ROOT / relative).stat().st_size
        result.update(
            status="gif",
            video_url=entry["video_url"],
            preview_gif=relative,
            bytes=size,
            detail="already present",
        )
        return result
    source = resolve_source(entry)
    if not source:
        result["detail"] = "no downloadable video"
        return result
    destination = ROOT / relative
    last_detail = "download failed"
    for candidate in source_candidates(source):
        try:
            made, detail = encode_gif(candidate, destination)
        except (subprocess.SubprocessError, OSError) as error:
            made, detail = False, str(error)[:240]
        last_detail = detail
        if made:
            result.update(
                status="gif",
                video_url=candidate,
                preview_gif=relative,
                bytes=destination.stat().st_size,
                detail=detail,
            )
            return result
    result["detail"] = last_detail
    return result


def apply_result(entry: dict, result: dict) -> None:
    if result["status"] != "gif":
        return
    entry["video_url"] = result["video_url"]
    entry["preview_gif"] = result["preview_gif"]


def main() -> int:
    entries = load_entries()
    by_id = {entry["id"]: entry for entry in entries}
    chosen = featured_videos(entries)
    print(f"featured videos {len(chosen)}", flush=True)
    results: list[dict] = []
    done = 0
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = {pool.submit(build_one, entry): entry["id"] for entry in chosen}
        for future in as_completed(futures):
            entry_id = futures[future]
            try:
                result = future.result()
            except Exception as error:  # noqa: BLE001 — one card must not abort the batch
                result = {
                    "id": entry_id,
                    "status": "still",
                    "video_url": "",
                    "preview_gif": "",
                    "bytes": 0,
                    "detail": f"unexpected: {error}"[:240],
                }
            apply_result(by_id[entry_id], result)
            results.append(result)
            done += 1
            print(f"{done}/{len(chosen)} {result['status']} {entry_id} {result['detail']}", flush=True)
            if done % 8 == 0:
                write_entries(entries)
    write_entries(entries)
    gif_count = sum(1 for item in results if item["status"] == "gif")
    still_count = len(results) - gif_count
    total_bytes = sum(item["bytes"] for item in results if item["status"] == "gif")
    report = {
        "featured_videos": len(chosen),
        "gifs": gif_count,
        "stills": still_count,
        "bytes": total_bytes,
        "results": results,
    }
    REPORT_PATH.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"gifs={gif_count} stills={still_count} bytes={total_bytes}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
