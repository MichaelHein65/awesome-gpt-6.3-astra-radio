#!/usr/bin/env python3
"""Append one work to data/works.jsonl and rebuild the Markdown pages."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import build_readme  # noqa: E402
from catalog import (  # noqa: E402
    ROOT,
    canonical_key,
    canonical_url,
    category_ids,
    is_direct_video_url,
    is_nsfw,
    load_entries,
    one_line,
    preview_gif_relative,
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
    parser.add_argument("--preview", default="", help="Original still URL. Do not pass a file from this repo.")
    parser.add_argument(
        "--video-url",
        default="",
        help="Original mp4/webm/mov/m4v URL. The ▶ control opens it. Omit to link the post.",
    )
    parser.add_argument(
        "--preview-gif",
        default="",
        help="Optional README GIF at assets/previews/<id>.gif. Omit on a new entry; the still still renders.",
    )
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
    video_url = args.video_url.strip()
    if not video_url and is_direct_video_url(args.preview):
        video_url = args.preview.strip()
    if video_url and not is_direct_video_url(video_url):
        reject("Video URL must be an https link ending in .mp4, .webm, .mov, or .m4v.")
    url = canonical_url(args.url)
    entries = load_entries()
    key = canonical_key(url)
    if any(canonical_key(entry["url"]) == key for entry in entries):
        reject(f"Duplicate URL: {url}")
    entry_id = args.id.strip() or key.replace(":", "-")
    if any(entry["id"] == entry_id for entry in entries):
        reject(f"Duplicate id: {entry_id}")
    preview_gif = args.preview_gif.strip()
    expected_gif = preview_gif_relative(entry_id)
    if preview_gif:
        if not expected_gif or preview_gif != expected_gif:
            reject(f"Preview GIF must be {expected_gif or 'assets/previews/<id>.gif'}")
        if not (ROOT / preview_gif).is_file():
            reject(f"Preview GIF is missing: {preview_gif}")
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
            "video_url": video_url,
            "preview_gif": preview_gif,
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
