#!/usr/bin/env python3
"""Check every non-X URL in the catalog, plus a fixed sample of X posts.

X and twimg URLs are not all fetched: X blocks bulk checks. A failed non-X
demo or preview is cleared. A failed non-X primary URL drops that entry.
"""

from __future__ import annotations

import json
import random
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from catalog import (  # noqa: E402
    DATA_PATH,
    is_x_url,
    load_entries,
    needs_http_check,
    write_entries,
)

USER_AGENT = "Mozilla/5.0 (compatible; awesome-gpt-6.3-astra-linkcheck/1.0)"
SAMPLE_SIZE = 15
REPORT_PATH = Path("/tmp/astra-link-report.json")


def fetch_status(url: str) -> int:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT}, method="GET")
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            response.read(256)
            return int(response.status)
    except urllib.error.HTTPError as error:
        return int(error.code)
    except Exception:  # noqa: BLE001 — network failures become status 0
        return 0


def check_all(urls: list[str]) -> dict[str, int]:
    results: dict[str, int] = {}
    with ThreadPoolExecutor(max_workers=12) as pool:
        future_map = {pool.submit(fetch_status, url): url for url in urls}
        done = 0
        for future in as_completed(future_map):
            url = future_map[future]
            try:
                status = future.result()
            except Exception:  # noqa: BLE001
                status = 0
            if status == 0 or status >= 500:
                status = fetch_status(url)
            results[url] = status
            done += 1
            if done % 25 == 0:
                print(f"checked {done}/{len(urls)}", file=sys.stderr)
    return results


def primary_urls(entry: dict) -> list[str]:
    urls = [entry.get("url") or ""]
    if entry.get("url_zh"):
        urls.append(entry["url_zh"])
    return [url for url in urls if needs_http_check(url)]


def optional_urls(entry: dict) -> list[str]:
    urls = [entry.get("demo_url") or "", entry.get("preview") or "", entry.get("video_url") or ""]
    return [url for url in urls if needs_http_check(url)]


def main() -> int:
    entries = load_entries()
    needed: list[str] = []
    seen: set[str] = set()
    for entry in entries:
        for url in primary_urls(entry) + optional_urls(entry):
            if url not in seen:
                seen.add(url)
                needed.append(url)
    print(f"non-X URLs to check: {len(needed)}", file=sys.stderr)
    status_by_url = check_all(needed)

    x_posts = [entry["url"] for entry in entries if is_x_url(entry.get("url") or "")]
    sample = random.Random(15).sample(x_posts, min(SAMPLE_SIZE, len(x_posts)))
    print(f"X sample: {len(sample)}", file=sys.stderr)
    x_status = {url: fetch_status(url) for url in sample}

    kept = []
    dropped = []
    cleared = []
    for entry in entries:
        primaries = primary_urls(entry)
        bad_primary = [url for url in primaries if status_by_url.get(url, 0) // 100 != 2]
        if bad_primary:
            dropped.append({"id": entry["id"], "urls": bad_primary, "status": {url: status_by_url.get(url) for url in bad_primary}})
            continue
        for field in ("demo_url", "preview", "video_url"):
            url = entry.get(field) or ""
            if needs_http_check(url) and status_by_url.get(url, 0) // 100 != 2:
                cleared.append({"id": entry["id"], "field": field, "url": url, "status": status_by_url.get(url)})
                entry[field] = ""
        kept.append(entry)

    write_entries(kept)
    failed = {url: code for url, code in status_by_url.items() if code // 100 != 2}
    report = {
        "checked_non_x": len(needed),
        "non_x_ok": len(needed) - len(failed),
        "non_x_failed": failed,
        "dropped_entries": dropped,
        "cleared_fields": cleared,
        "x_sample": x_status,
        "kept": len(kept),
    }
    REPORT_PATH.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"kept {len(kept)} dropped {len(dropped)} cleared {len(cleared)} "
        f"non_x_failed {len(failed)} x_sample {x_status}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
