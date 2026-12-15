#!/usr/bin/env python3
"""Append one work to data/works.jsonl and rebuild the Markdown pages."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import build_readme  # noqa: E402
from catalog import (  # noqa: E402
    canonical_key,
    canonical_url,
    category_ids,
    is_nsfw,
    load_entries,
    one_line,
    write_entries,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Add one GPT-6.3 Astra entry and rebuild the list.")
    parser.add_argument("--title", required=True)
    parser.add_argument("--title-zh", default="")
    parser.add_argument("--url", required=True, help="Public URL, usually the original X post.")
    parser.add_argument("--author", required=True, help="Handle or name, with or without @.")
    parser.add_argument("--author-url", required=True)
    parser.add_argument("--category", required=True, choices=category_ids())
    parser.add_argument("--description-en", required=True)
    parser.add_argument("--description-zh", default="")
    parser.add_argument("--prompt", default="")
    parser.add_argument("--preview", default="", help="Original image or video URL. Do not pass a file from this repo.")
    parser.add_argument("--demo-url", default="")
    parser.add_argument("--date", default="", help="YYYY-MM-DD if you know it.")
    parser.add_argument("--id", default="")
    return parser.parse_args()


def reject(message: str) -> None:
    raise SystemExit(message)


def main() -> int:
    args = parse_args()
    title = one_line(args.title)
    description = one_line(args.description_en)
    prompt = args.prompt.strip()
    if is_nsfw(title, args.title_zh, description, args.description_zh, prompt):
        reject("Refusing NSFW entry.")
    if not args.url.startswith("https://") or not args.author_url.startswith("https://"):
        reject("URL and author URL must start with https://")
    if args.preview and (not args.preview.startswith("https://") or args.preview.startswith("assets/")):
        reject("Preview must be an https URL on the author's host, not a file in this repo.")
    url = canonical_url(args.url)
    entries = load_entries()
    key = canonical_key(url)
    if any(canonical_key(entry["url"]) == key for entry in entries):
        reject(f"Duplicate URL: {url}")
    entry_id = args.id.strip() or key.replace(":", "-")
    if any(entry["id"] == entry_id for entry in entries):
        reject(f"Duplicate id: {entry_id}")
    entries.append(
        {
            "id": entry_id,
            "title": title,
            "title_zh": one_line(args.title_zh),
            "url": url,
            "url_zh": "",
            "author_handle": args.author.lstrip("@"),
            "author_url": args.author_url,
            "category": args.category,
            "description_en": description,
            "description_zh": one_line(args.description_zh),
            "prompt": prompt,
            "preview": args.preview,
            "demo_url": canonical_url(args.demo_url) if args.demo_url else "",
            "date": args.date[:10],
            "kind": "work",
            "likes": 0,
            "source_list": ["manual"],
        }
    )
    write_entries(entries)
    status = build_readme.main()
    if status != 0:
        reject("Catalog updated, but rebuilding the pages failed.")
    print(f"Added {entry_id}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
