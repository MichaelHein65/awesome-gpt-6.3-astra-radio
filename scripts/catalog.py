"""Shared catalog rules for the GPT-6.3 Astra list.

People read the generated Markdown. data/works.jsonl is the catalog.
source_list stays in the data file and is not rendered.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "works.jsonl"
WORKS_DIR = ROOT / "works"

# Anchor id, English heading, Chinese heading, parent group.
CATEGORIES: list[tuple[str, str, str, str]] = [
    ("websites-ui", "Websites & UI", "网站与界面", "showcase"),
    ("games", "Games", "游戏", "showcase"),
    ("3d-webgl", "3D & WebGL", "3D 与 WebGL", "showcase"),
    ("animation-video", "Animation & Video", "动画与视频", "showcase"),
    ("dataviz", "Data viz", "数据可视化", "showcase"),
    ("agents-automation", "Agents & Automation", "智能体与自动化", "showcase"),
    ("creative-coding", "Creative coding", "创意编程", "showcase"),
    ("use-cases", "Use Cases", "使用场景", "topic"),
    ("prompts", "Prompts", "提示词", "topic"),
    ("tutorials", "Tutorials & Guides", "教程与指南", "topic"),
    ("benchmarks", "Benchmarks & Evaluations", "基准与评测", "topic"),
    ("comparisons", "Comparisons", "对比", "topic"),
    ("tools", "Tools & Integrations", "工具与集成", "topic"),
    ("official", "Official Resources", "官方资料", "topic"),
    ("community", "Community & News", "社区与动态", "topic"),
]

CATEGORY_BY_ID = {item[0]: item for item in CATEGORIES}
VISUAL_CATEGORIES = {
    "websites-ui",
    "games",
    "3d-webgl",
    "animation-video",
    "dataviz",
    "creative-coding",
    "comparisons",
}
FEATURED_COUNT = 8
EMBEDDED_PREVIEWS = 3

FIELDS = [
    "id",
    "title",
    "title_zh",
    "url",
    "url_zh",
    "author_handle",
    "author_url",
    "category",
    "description_en",
    "description_zh",
    "prompt",
    "preview",
    "video_url",
    "preview_gif",
    "demo_url",
    "date",
    "kind",
    "likes",
    "source_list",
]

# Blank values stay off the line so older entries and new ones share a shape.
OMIT_WHEN_BLANK = {"video_url", "preview_gif"}
VIDEO_EXTENSIONS = (".mp4", ".webm", ".mov", ".m4v")
VIDEO_PREVIEW_MARKERS = (
    "amplify_video_thumb",
    "ext_tw_video_thumb",
    "tweet_video_thumb",
)
GIF_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,80}")

NSFW_PATTERN = re.compile(
    r"\b(nsfw|porn|porno|hentai|nude|nudes|naked|erotic|onlyfans|xxx)\b|色情|裸体|裸照|性爱",
    re.IGNORECASE,
)
STATUS_PATTERN = re.compile(
    r"(?:https?://)?(?:www\.)?(?:x|twitter)\.com/([^/?#]+)/status/(\d+)",
    re.IGNORECASE,
)
TRACKING_KEYS = {
    "utm_source",
    "utm_medium",
    "utm_campaign",
    "utm_content",
    "utm_term",
    "utm_id",
    "ref_src",
    "s",
    "t",
    "ref",
}
X_HOSTS = {"x.com", "www.x.com", "twitter.com", "www.twitter.com", "mobile.twitter.com", "t.co"}


def category_ids() -> list[str]:
    return [item[0] for item in CATEGORIES]


def is_nsfw(*parts: str) -> bool:
    blob = "\n".join(part for part in parts if part)
    return bool(NSFW_PATTERN.search(blob))


def host_of(url: str) -> str:
    return urlsplit(url).netloc.lower()


def is_x_url(url: str) -> bool:
    host = host_of(url)
    return host in X_HOSTS or host.endswith(".twitter.com") or host.endswith(".x.com")


def is_twimg(url: str) -> bool:
    host = host_of(url)
    return host.endswith("twimg.com")


def is_direct_video_url(url: str) -> bool:
    if not url or not url.startswith("https://"):
        return False
    path = urlsplit(url).path.lower()
    return path.endswith(VIDEO_EXTENSIONS)


def is_video_entry(entry: dict) -> bool:
    """A card is a video when we have a file, or the still is a video thumbnail."""
    if is_direct_video_url(entry.get("video_url") or ""):
        return True
    preview = entry.get("preview") or ""
    if is_direct_video_url(preview):
        return True
    path = urlsplit(preview).path.lower()
    return any(marker in path for marker in VIDEO_PREVIEW_MARKERS)


def direct_video_url(entry: dict) -> str:
    """Mp4 (or similar) to open, or empty when the card can only link to the post."""
    video = (entry.get("video_url") or "").strip()
    if is_direct_video_url(video):
        return video
    preview = (entry.get("preview") or "").strip()
    if is_direct_video_url(preview):
        return preview
    return ""


def preview_gif_relative(entry_id: str) -> str:
    if not GIF_ID.fullmatch(entry_id or ""):
        return ""
    return f"assets/previews/{entry_id}.gif"


def readable_preview_gif(entry: dict, root: Path = ROOT) -> str:
    """Repo-relative GIF for this entry, or empty when the field or file is unusable."""
    relative = blank(entry.get("preview_gif"))
    expected = preview_gif_relative(blank(entry.get("id")))
    if not expected or relative != expected:
        return ""
    if not (root / relative).is_file():
        return ""
    return relative


def needs_http_check(url: str) -> bool:
    if not url or not url.startswith("https://"):
        return False
    if is_x_url(url) or is_twimg(url):
        return False
    if "awesome-gpt-6.3-astra" in url:
        return False
    return True


def canonical_key(url: str) -> str:
    match = STATUS_PATTERN.search(url or "")
    if match:
        return f"x:{match.group(2)}"
    parts = urlsplit(url or "")
    kept = [
        (key, value)
        for key, value in parse_qsl(parts.query, keep_blank_values=True)
        if key.lower() not in TRACKING_KEYS
    ]
    path = parts.path.rstrip("/") or "/"
    query = urlencode(kept)
    return f"web:{parts.netloc.lower()}{path}?{query}" if query else f"web:{parts.netloc.lower()}{path}"


def canonical_url(url: str) -> str:
    match = STATUS_PATTERN.search(url or "")
    if match:
        handle, status_id = match.group(1), match.group(2)
        return f"https://x.com/{handle}/status/{status_id}"
    parts = urlsplit(url or "")
    kept = [
        (key, value)
        for key, value in parse_qsl(parts.query, keep_blank_values=True)
        if key.lower() not in TRACKING_KEYS
    ]
    path = parts.path or "/"
    if path != "/" and path.endswith("/"):
        path = path.rstrip("/")
    return urlunsplit((parts.scheme or "https", parts.netloc, path, urlencode(kept), ""))


def blank(value: object) -> str:
    if value is None:
        return ""
    return str(value).strip()


def one_line(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def link_text(text: str) -> str:
    cleaned = one_line(text).replace("[", "(").replace("]", ")")
    return cleaned or "Untitled"


def load_entries(path: Path = DATA_PATH) -> list[dict]:
    if not path.exists():
        raise SystemExit(f"Missing catalog: {path}")
    entries: list[dict] = []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as error:
        raise SystemExit(f"Could not read {path}: {error}") from error
    for line_number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            raw = json.loads(line)
        except json.JSONDecodeError as error:
            raise SystemExit(f"{path}:{line_number} is not JSON: {error}") from error
        entries.append(normalize_record(raw))
    return entries


def normalize_record(raw: dict) -> dict:
    record = {field: raw.get(field, "") for field in FIELDS}
    record["title"] = one_line(blank(record["title"]))
    record["title_zh"] = one_line(blank(record["title_zh"]))
    record["description_en"] = one_line(blank(record["description_en"]))
    record["description_zh"] = one_line(blank(record["description_zh"]))
    record["prompt"] = blank(record["prompt"]).strip()
    record["url"] = canonical_url(blank(record["url"]))
    record["url_zh"] = canonical_url(blank(record["url_zh"])) if blank(record["url_zh"]) else ""
    record["author_handle"] = blank(record["author_handle"]).lstrip("@")
    record["author_url"] = blank(record["author_url"])
    record["preview"] = blank(record["preview"])
    record["video_url"] = blank(record["video_url"])
    if record["video_url"] and not is_direct_video_url(record["video_url"]):
        record["video_url"] = ""
    record["preview_gif"] = blank(record["preview_gif"])
    if record["preview_gif"] != preview_gif_relative(blank(record["id"])):
        record["preview_gif"] = ""
    record["demo_url"] = blank(record["demo_url"])
    record["date"] = blank(record["date"])[:10]
    record["kind"] = blank(record["kind"]) or "work"
    record["category"] = blank(record["category"])
    record["id"] = blank(record["id"])
    likes = raw_likes(record.get("likes"))
    record["likes"] = likes
    sources = record.get("source_list") or []
    if isinstance(sources, str):
        sources = [sources]
    record["source_list"] = [blank(item) for item in sources if blank(item)]
    return record


def raw_likes(value: object) -> int:
    try:
        return max(0, int(value or 0))
    except (TypeError, ValueError):
        return 0


def dump_line(record: dict) -> str:
    ordered = {}
    for field in FIELDS:
        value = record.get(field, "")
        if field in OMIT_WHEN_BLANK and not value:
            continue
        ordered[field] = value
    return json.dumps(ordered, ensure_ascii=False, separators=(",", ":"))


def write_entries(entries: list[dict], path: Path = DATA_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    body = "\n".join(dump_line(normalize_record(entry)) for entry in entries)
    path.write_text(body + ("\n" if body else ""), encoding="utf-8")


def sort_entries(entries: list[dict]) -> list[dict]:
    return sorted(entries, key=lambda entry: (-int(entry.get("likes") or 0), entry.get("date") or "", entry["id"]))


def prompts_for(entries: list[dict]) -> list[dict]:
    return [entry for entry in entries if entry.get("prompt") or entry.get("category") == "prompts"]


def entries_for_category(entries: list[dict], category_id: str) -> list[dict]:
    if category_id == "prompts":
        return sort_entries(prompts_for(entries))
    return sort_entries([entry for entry in entries if entry.get("category") == category_id])
