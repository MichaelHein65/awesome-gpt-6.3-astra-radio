#!/usr/bin/env python3
"""Build data/works.jsonl from the two CC0 upstream catalogs.

Both upstream LICENSE files are CC0 1.0 Universal. This script keeps each
work's author, and stores source_list only as data. It does not write docs.
"""

from __future__ import annotations

import json
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from catalog import (  # noqa: E402
    DATA_PATH,
    canonical_key,
    canonical_url,
    dump_line,
    is_nsfw,
    is_twimg,
    is_x_url,
    load_entries,
    one_line,
    write_entries,
)

CACHE = Path("/tmp/upstream")
FLOWITH_CASES = "https://raw.githubusercontent.com/flowith-ai/awesome-gpt-6.3-astra/main/data/cases.jsonl"
FLOWITH_RESOURCES = "https://raw.githubusercontent.com/flowith-ai/awesome-gpt-6.3-astra/main/data/resources.jsonl"
DATAELEMENT_WORKS = "https://raw.githubusercontent.com/dataelement/awesome-gpt-6.3-astra/main/data/works.json"

FLOWITH_CATEGORY = {
    "av": "animation-video",
    "3d": "3d-webgl",
    "compare": "comparisons",
    "games": "games",
    "visuals": "creative-coding",
    "agents": "agents-automation",
    "ui": "websites-ui",
    "education": "use-cases",
    "engineering": "creative-coding",
    "dataviz": "dataviz",
    "official": "official",
}
ASTRA_PATTERN = re.compile(r"6\.3\s*astra", re.IGNORECASE)
SOL_TITLE_PATTERN = re.compile(r"6\.3\s*sol", re.IGNORECASE)
YOUTUBE_WATCH = re.compile(r"^https://(www\.)?youtube\.com/watch/?$", re.IGNORECASE)

MANUAL_SEEDS = [
    {
        "id": "openai-api-pricing",
        "title": "API pricing",
        "title_zh": "API 价格",
        "url": "https://developers.openai.com/api/docs/pricing",
        "author_handle": "OpenAI",
        "author_url": "https://openai.com",
        "category": "official",
        "description_en": "Processing tiers and billing details. The GPT-6.3 Astra model page points here.",
        "description_zh": "处理档位和计费说明。GPT-6.3 Astra 模型页指向这里。",
        "kind": "resource",
    },
    {
        "id": "migrate-to-responses",
        "title": "Migrate to the Responses API",
        "title_zh": "迁移到 Responses API",
        "url": "https://developers.openai.com/api/docs/guides/migrate-to-responses",
        "author_handle": "OpenAI",
        "author_url": "https://openai.com",
        "category": "tutorials",
        "description_en": "How Chat Completions maps onto Responses. The examples use gpt-6.3-astra.",
        "description_zh": "Chat Completions 如何对应到 Responses。示例使用 gpt-6.3-astra。",
        "kind": "resource",
    },
    {
        "id": "vals-code-migration",
        "title": "Code Migration leaderboard",
        "title_zh": "代码迁移排行榜",
        "url": "https://www.vals.ai/benchmarks/code-migration-v1-1",
        "author_handle": "ValsAI",
        "author_url": "https://www.vals.ai",
        "category": "benchmarks",
        "description_en": "Code-migration benchmark cited in OpenAI's GPT-6.3 Astra launch post.",
        "description_zh": "OpenAI 的 GPT-6.3 Astra 发布说明里引用的代码迁移基准。",
        "kind": "resource",
    },
    {
        "id": "chatgpt",
        "title": "ChatGPT",
        "title_zh": "ChatGPT",
        "url": "https://chatgpt.com/",
        "author_handle": "OpenAI",
        "author_url": "https://openai.com",
        "category": "tools",
        "description_en": "The launch post says GPT-6.3 Astra is rolling out here for Plus, Pro, Business, Edu, and Enterprise.",
        "description_zh": "发布说明写明，Plus、Pro、Business、Edu、Enterprise 会在这里用上 GPT-6.3 Astra。",
        "kind": "resource",
    },
    {
        "id": "chatgpt-codex",
        "title": "Codex in ChatGPT",
        "title_zh": "ChatGPT 里的 Codex",
        "url": "https://chatgpt.com/codex/",
        "author_handle": "OpenAI",
        "author_url": "https://openai.com",
        "category": "tools",
        "description_en": "Codex product page in ChatGPT.",
        "description_zh": "ChatGPT 中的 Codex 产品页。",
        "kind": "resource",
    },
    {
        "id": "openai-python",
        "title": "openai-python",
        "title_zh": "openai-python",
        "url": "https://github.com/openai/openai-python",
        "author_handle": "openai",
        "author_url": "https://github.com/openai",
        "category": "tools",
        "description_en": "Official Python SDK used in the API examples.",
        "description_zh": "API 示例使用的官方 Python SDK。",
        "kind": "resource",
    },
    {
        "id": "openai-node",
        "title": "openai-node",
        "title_zh": "openai-node",
        "url": "https://github.com/openai/openai-node",
        "author_handle": "openai",
        "author_url": "https://github.com/openai",
        "category": "tools",
        "description_en": "Official Node.js SDK used in the API examples.",
        "description_zh": "API 示例使用的官方 Node.js SDK。",
        "kind": "resource",
    },
    {
        "id": "codex-cli-0-177-3",
        "title": "Codex CLI 0.177.3",
        "title_zh": "Codex CLI 0.177.3",
        "url": "https://github.com/openai/codex/releases/tag/rust-v0.177.3",
        "author_handle": "openai",
        "author_url": "https://github.com/openai",
        "category": "tools",
        "description_en": "Release notes: GPT-6.3 Astra becomes the default model in the bundled catalog, and is listed for Amazon Bedrock and Google Vertex AI.",
        "description_zh": "发布说明：GPT-6.3 Astra 成为内置模型目录的默认模型，并列入 Amazon Bedrock 和 Google Vertex AI。",
        "kind": "resource",
        "date": "2026-12-11",
    },
    {
        "id": "chatgpt-codex-changelog",
        "title": "ChatGPT and Codex changelog",
        "title_zh": "ChatGPT 与 Codex 更新日志",
        "url": "https://learn.chatgpt.com/docs/changelog",
        "author_handle": "OpenAI",
        "author_url": "https://openai.com",
        "category": "community",
        "description_en": "The 11 December 2026 entry for Codex CLI 0.177.3 says GPT-6.3 Astra is the default model in the bundled catalog.",
        "description_zh": "2026 年 12 月 11 日 Codex CLI 0.177.3 的条目写明，GPT-6.3 Astra 是内置目录的默认模型。",
        "kind": "resource",
        "date": "2026-12-11",
    },
]


def download(url: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists() and destination.stat().st_size > 0:
        return
    request = urllib.request.Request(url, headers={"User-Agent": "awesome-gpt-6.3-astra-import"})
    try:
        with urllib.request.urlopen(request, timeout=90) as response:
            destination.write_bytes(response.read())
    except Exception as error:  # noqa: BLE001 — surface the failed download and stop
        raise SystemExit(f"Could not download {url}: {error}") from error


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def first_demo(links: list) -> str:
    for link in links or []:
        url = link.get("url") if isinstance(link, dict) else str(link or "")
        url = url.strip()
        if not url.startswith("https://"):
            continue
        if is_x_url(url) or is_twimg(url) or "awesome-gpt-6.3-astra" in url:
            continue
        if YOUTUBE_WATCH.match(url.split("?")[0]):
            continue
        return canonical_url(url)
    return ""


def preview_url(url: str) -> str:
    cleaned = (url or "").strip()
    if not cleaned.startswith("https://"):
        return ""
    if "awesome-gpt-6.3-astra" in cleaned:
        return ""
    return cleaned


def map_more(case: dict) -> str:
    title = (case.get("title") or {}).get("en") or ""
    lowered = title.lower()
    stack = set(case.get("stack") or [])
    if stack & {"threejs", "blender", "gpu"}:
        return "3d-webgl"
    if "web" in stack:
        return "websites-ui"
    if "code-video" in stack:
        return "animation-video"
    if "engines" in stack and "game" in lowered:
        return "games"
    if any(hint in lowered for hint in ("reacting", "review", "notes on", "thoughts on")):
        return "community"
    if case.get("vs"):
        return "comparisons"
    return "creative-coding"


def map_flowith_work(case: dict) -> str:
    category = case.get("category") or ""
    if category == "more":
        return map_more(case)
    mapped = FLOWITH_CATEGORY.get(category)
    if not mapped:
        raise SystemExit(f"Unknown flowith category {category!r} on {case.get('id')}")
    return mapped


def map_resource(resource: dict) -> str:
    category = resource.get("category") or ""
    kind = resource.get("kind") or ""
    title = ((resource.get("title") or {}).get("en") or "").lower()
    if category == "official":
        return "official"
    if category == "benchmarks":
        return "benchmarks"
    if category == "reading":
        return "community"
    if category == "tools":
        return "tools"
    if category == "guides":
        return "tutorials"
    if category == "code":
        return "tools" if kind == "github" else "creative-coding"
    if category == "styles":
        return "prompts" if "prompt" in title else "tutorials"
    raise SystemExit(f"Unknown resource category {category!r} on {resource.get('id')}")


def richness(record: dict) -> int:
    score = len(record.get("description_en") or "") + len(record.get("description_zh") or "")
    if record.get("prompt"):
        score += 80
    if record.get("preview"):
        score += 30
    if record.get("title_zh"):
        score += 20
    if record.get("author_url"):
        score += 10
    if record.get("kind") == "work":
        score += 40
    return score


def merge_records(left: dict, right: dict) -> dict:
    primary, secondary = (left, right) if richness(left) >= richness(right) else (right, left)
    merged = dict(primary)
    for field in (
        "description_en",
        "description_zh",
        "prompt",
        "preview",
        "video_url",
        "preview_gif",
        "demo_url",
        "title_zh",
        "author_url",
        "author_handle",
        "date",
        "url_zh",
    ):
        if not merged.get(field) and secondary.get(field):
            merged[field] = secondary[field]
    merged["likes"] = max(int(left.get("likes") or 0), int(right.get("likes") or 0))
    sources: list[str] = []
    for source in list(left.get("source_list") or []) + list(right.get("source_list") or []):
        if source not in sources:
            sources.append(source)
    merged["source_list"] = sources
    if left.get("kind") == "work" or right.get("kind") == "work":
        work = left if left.get("kind") == "work" else right
        merged["kind"] = "work"
        merged["category"] = work["category"]
        merged["id"] = work["id"]
    return merged


def empty_record() -> dict:
    return {
        "id": "",
        "title": "",
        "title_zh": "",
        "url": "",
        "url_zh": "",
        "author_handle": "",
        "author_url": "",
        "category": "",
        "description_en": "",
        "description_zh": "",
        "prompt": "",
        "preview": "",
        "video_url": "",
        "preview_gif": "",
        "demo_url": "",
        "date": "",
        "kind": "work",
        "likes": 0,
        "source_list": [],
    }


def from_flowith_case(case: dict) -> dict:
    author = case.get("author") or {}
    title = case.get("title") or {}
    what = case.get("what") or {}
    record = empty_record()
    record.update(
        {
            "id": case["id"],
            "title": one_line(title.get("en") or ""),
            "title_zh": one_line(title.get("zh") or ""),
            "url": canonical_url(case.get("post") or ""),
            "author_handle": (author.get("handle") or author.get("name") or "").lstrip("@"),
            "author_url": author.get("url") or "",
            "category": map_flowith_work(case),
            "description_en": one_line(what.get("en") or ""),
            "description_zh": one_line(what.get("zh") or ""),
            "prompt": (case.get("prompt") or "").strip(),
            "preview": preview_url(case.get("cover") or "") or preview_url(case.get("mp4") or ""),
            "demo_url": first_demo(case.get("links") or []),
            "date": (case.get("posted") or "")[:10],
            "kind": "work",
            "likes": int(case.get("likes") or 0),
            "source_list": ["flowith"],
        }
    )
    return record


def from_flowith_resource(resource: dict) -> dict:
    title = resource.get("title") or {}
    what = resource.get("what") or {}
    by = resource.get("by") or ""
    record = empty_record()
    record.update(
        {
            "id": resource["id"],
            "title": one_line(title.get("en") or ""),
            "title_zh": one_line(title.get("zh") or ""),
            "url": canonical_url(resource.get("url") or ""),
            "author_handle": by.lstrip("@"),
            "author_url": author_url_for_name(by),
            "category": map_resource(resource),
            "description_en": one_line(what.get("en") or ""),
            "description_zh": one_line(what.get("zh") or ""),
            "date": "",
            "kind": "resource",
            "likes": 0,
            "source_list": ["flowith"],
        }
    )
    if record["id"] == "openai-launch-post":
        record["url_zh"] = "https://openai.com/zh-Hans-CN/index/introducing-gpt-6-3-astra/"
    return record


def author_url_for_name(name: str) -> str:
    known = {
        "OpenAI": "https://openai.com",
        "Simon Willison": "https://github.com/simonw",
        "Artificial Analysis": "https://artificialanalysis.ai",
        "Vals AI": "https://www.vals.ai",
    }
    return known.get(name, "")


def from_dataelement(work: dict) -> dict | None:
    title = work.get("title") or ""
    description = work.get("description") or ""
    if SOL_TITLE_PATTERN.search(title):
        return None
    if not ASTRA_PATTERN.search(f"{title}\n{description}"):
        return None
    handle = (work.get("author") or "").lstrip("@")
    videos = work.get("videos") or []
    preview = ""
    if videos and isinstance(videos[0], dict):
        preview = preview_url(videos[0].get("url") or "")
    lowered = title.lower()
    category = "comparisons" if " vs " in lowered or "对比" in (work.get("title_zh") or "") else "animation-video"
    record = empty_record()
    record.update(
        {
            "id": f"x-{work['post'].rstrip('/').split('/')[-1]}",
            "title": one_line(title),
            "title_zh": one_line(work.get("title_zh") or ""),
            "url": canonical_url(work.get("post") or ""),
            "author_handle": handle,
            "author_url": f"https://x.com/{handle}" if handle else "",
            "category": category,
            "description_en": one_line(description),
            "description_zh": one_line(work.get("description_zh") or ""),
            "preview": preview,
            "date": "",
            "kind": "work",
            "likes": int(work.get("likes") or 0),
            "source_list": ["dataelement"],
        }
    )
    return record


def from_seed(seed: dict) -> dict:
    record = empty_record()
    record.update(seed)
    record["url"] = canonical_url(record["url"])
    record["source_list"] = ["manual"]
    record["kind"] = record.get("kind") or "resource"
    return record


def carry_local_media(entries: list[dict]) -> None:
    """Keep GIF paths and mp4 URLs when a rebuild matches an id already on disk."""
    if not DATA_PATH.exists():
        return
    try:
        previous = {item["id"]: item for item in load_entries()}
    except SystemExit:
        return
    for entry in entries:
        old = previous.get(entry.get("id") or "")
        if not old:
            continue
        if not entry.get("video_url") and old.get("video_url"):
            entry["video_url"] = old["video_url"]
        if not entry.get("preview_gif") and old.get("preview_gif"):
            entry["preview_gif"] = old["preview_gif"]


def reject_nsfw(record: dict) -> bool:
    return is_nsfw(
        record.get("title", ""),
        record.get("title_zh", ""),
        record.get("description_en", ""),
        record.get("description_zh", ""),
        record.get("prompt", ""),
    )


def main() -> int:
    CACHE.mkdir(parents=True, exist_ok=True)
    download(FLOWITH_CASES, CACHE / "cases.jsonl")
    download(FLOWITH_RESOURCES, CACHE / "resources.jsonl")
    download(DATAELEMENT_WORKS, CACHE / "works.json")

    cases = load_jsonl(CACHE / "cases.jsonl")
    resources = load_jsonl(CACHE / "resources.jsonl")
    dataelement = json.loads((CACHE / "works.json").read_text(encoding="utf-8"))

    merged: dict[str, dict] = {}
    order: list[str] = []
    dropped_nsfw = 0
    dropped_not_astra = 0
    dataelement_added = 0

    def upsert(record: dict) -> None:
        nonlocal dropped_nsfw
        if reject_nsfw(record):
            dropped_nsfw += 1
            return
        if not record.get("url") or not record.get("title"):
            return
        key = canonical_key(record["url"])
        if key in merged:
            merged[key] = merge_records(merged[key], record)
            return
        merged[key] = record
        order.append(key)

    for case in cases:
        upsert(from_flowith_case(case))
    for resource in resources:
        upsert(from_flowith_resource(resource))
    for work in dataelement:
        record = from_dataelement(work)
        if record is None:
            dropped_not_astra += 1
            continue
        before = canonical_key(record["url"]) in merged
        upsert(record)
        if not before:
            dataelement_added += 1
    for seed in MANUAL_SEEDS:
        upsert(from_seed(seed))

    entries = [merged[key] for key in order]
    carry_local_media(entries)
    seen_ids: set[str] = set()
    for entry in entries:
        base = entry["id"] or canonical_key(entry["url"]).replace(":", "-")
        candidate = base
        suffix = 2
        while candidate in seen_ids:
            candidate = f"{base}-{suffix}"
            suffix += 1
        entry["id"] = candidate
        seen_ids.add(candidate)

    write_entries(entries)
    counts: dict[str, int] = {}
    sources = {"flowith": 0, "dataelement": 0, "both": 0, "manual": 0}
    for entry in entries:
        counts[entry["category"]] = counts.get(entry["category"], 0) + 1
        tags = set(entry["source_list"])
        if tags == {"flowith", "dataelement"}:
            sources["both"] += 1
        elif "flowith" in tags:
            sources["flowith"] += 1
        elif "dataelement" in tags:
            sources["dataelement"] += 1
        elif "manual" in tags:
            sources["manual"] += 1
    print(f"cases {len(cases)} resources {len(resources)} dataelement {len(dataelement)}")
    print(f"kept {len(entries)} dropped_nsfw {dropped_nsfw} dropped_not_astra {dropped_not_astra}")
    print(f"dataelement_only_added {dataelement_added}")
    print("sources", json.dumps(sources, sort_keys=True))
    print("categories", json.dumps(counts, sort_keys=True))
    print("bytes", sum(len(dump_line(entry)) + 1 for entry in entries))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
