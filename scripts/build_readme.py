#!/usr/bin/env python3
"""Generate README files and per-category pages from data/works.jsonl."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from urllib.parse import urlsplit

from catalog import (  # noqa: E402
    CATEGORIES,
    DATA_PATH,
    ROOT,
    WORKS_DIR,
    direct_video_url,
    entries_for_category,
    is_video_entry,
    load_entries,
    readable_preview_gif,
)

TEMPLATES = ROOT / "templates"
README_EN = ROOT / "README.md"
README_ZH = ROOT / "README.zh-CN.md"
FORBIDDEN = (
    "flowith-ai/awesome-gpt-6.3-astra",
    "dataelement/awesome-gpt-6.3-astra",
    "source_list",
    "Acknowledgements",
    "## 致谢",
    "## Sources",
)


def heading(category_id: str, lang: str) -> str:
    _anchor, english, chinese, _group = next(item for item in CATEGORIES if item[0] == category_id)
    return chinese if lang == "zh" else english


def description_for(entry: dict, lang: str) -> str:
    if lang == "zh":
        return entry.get("description_zh") or entry.get("description_en") or ""
    return entry.get("description_en") or entry.get("description_zh") or ""


def title_for(entry: dict, lang: str) -> str:
    if lang == "zh" and entry.get("title_zh"):
        return entry["title_zh"]
    return entry["title"]


COLUMNS = 3
FEATURED_CARDS = 9
PAGE_SIZE = 120
IMAGE_SUFFIXES = (".jpg", ".jpeg", ".png", ".gif", ".webp")
MAX_DESC = 180


def html_text(value: str) -> str:
    return (
        (value or "")
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def html_url(value: str) -> str:
    return html_text((value or "").strip())


def is_image_preview(url: str) -> bool:
    if not url or not url.startswith("https://"):
        return False
    path = urlsplit(url).path.lower()
    if path.endswith(IMAGE_SUFFIXES):
        return True
    host = urlsplit(url).netloc.lower()
    return host == "pbs.twimg.com" and not path.endswith(".mp4")


def work_url(entry: dict, lang: str) -> str:
    if lang == "zh" and entry.get("url_zh"):
        return entry["url_zh"]
    return entry.get("url") or ""


def clip(text: str, limit: int = MAX_DESC) -> str:
    cleaned = " ".join((text or "").split())
    if len(cleaned) <= limit:
        return cleaned
    return cleaned[: limit - 1].rstrip() + "…"


def page_filename(category_id: str, lang: str, page_index: int) -> str:
    suffix = "" if page_index <= 1 else f"-{page_index}"
    if lang == "zh":
        return f"{category_id}{suffix}.zh-CN.md"
    return f"{category_id}{suffix}.md"


def chunks(items: list[dict], size: int) -> list[list[dict]]:
    if not items:
        return [[]]
    return [items[index : index + size] for index in range(0, len(items), size)]


def featured_cards(chosen: list[dict]) -> list[dict]:
    with_image = [entry for entry in chosen if is_image_preview(entry.get("preview") or "")]
    if len(with_image) >= 6:
        return with_image[:FEATURED_CARDS]
    rest = [entry for entry in chosen if entry not in with_image]
    return (with_image + rest)[:FEATURED_CARDS]


def section_blurb(category_id: str, lang: str, total: int, shown: int | None = None) -> str:
    if lang == "zh":
        blurbs = {
            "showcase": "能打开或能观看的作品。下面每个分类先列一批，完整列表在单独的页面。",
            "websites-ui": "网页、界面和前端。",
            "games": "游戏和可玩的交互。",
            "3d-webgl": "三维场景、WebGL 和空间作品。",
            "animation-video": "动画、影像和带声音的作品。",
            "dataviz": "数据可视化。",
            "agents-automation": "智能体和自动化流程。",
            "creative-coding": "创意编程，以及没有更窄分类的代码作品。",
            "use-cases": "用这个模型讲清楚一件事：讲解、模拟、课程。",
            "prompts": "带有公开提示词的条目。它们同时出现在各自的主题分类里。",
            "tutorials": "教程、迁移说明和做法笔记。",
            "benchmarks": "评测和基准。分数属于原作者或评测方，不是这份清单测的。",
            "comparisons": "同一任务、多个模型的对照。",
            "tools": "客户端、SDK 和集成。",
            "official": "OpenAI 自己的页面。",
            "community": "别人写的笔记和报道。",
        }
        shown_count = total if shown is None else shown
        featured = f"这里先列 {shown_count} 条，共 {total} 条。"
    else:
        blurbs = {
            "showcase": "Works you can open or watch. Each shelf below shows a short list and links to the full page.",
            "websites-ui": "Sites, interfaces, and front-end work.",
            "games": "Games and other playable pieces.",
            "3d-webgl": "3D scenes, WebGL, and spatial work.",
            "animation-video": "Animation, video, and pieces with sound.",
            "dataviz": "Data visualization.",
            "agents-automation": "Agents and automation.",
            "creative-coding": "Creative coding, plus code works that did not fit a narrower shelf.",
            "use-cases": "A real task explained or simulated with the model.",
            "prompts": "Entries that include a public prompt. They also stay in their topic category.",
            "tutorials": "Tutorials, migration notes, and how-to writeups.",
            "benchmarks": "Evaluations and benchmarks. Scores belong to the publisher, not to this list.",
            "comparisons": "The same task across more than one model.",
            "tools": "Clients, SDKs, and integrations.",
            "official": "Pages published by OpenAI.",
            "community": "Notes and reporting from other people.",
        }
        shown_count = total if shown is None else shown
        featured = f"Showing {shown_count} of {total}."
    text = blurbs.get(category_id, "")
    if category_id == "showcase" or shown is None:
        return text
    return f"{text} {featured}".strip()


def render_play_badge(entry: dict, lang: str, post_url: str) -> str:
    """GitHub drops overlay CSS, so the control is a real link with a ▶ keycap."""
    if not is_video_entry(entry):
        return ""
    video = direct_video_url(entry)
    target = video or post_url
    if not target.startswith("https://"):
        return ""
    if video:
        label = "播放原视频" if lang == "zh" else "Play the original video"
    else:
        label = "打开原帖" if lang == "zh" else "Open the original post"
    return f'<a href="{html_url(target)}" title="{html_text(label)}"><kbd>▶</kbd></a>'


def card_image(entry: dict, preview: str, show_gif: bool) -> str:
    if show_gif:
        gif = readable_preview_gif(entry)
        if gif:
            return gif
    if is_image_preview(preview):
        return preview
    return ""


def render_card(entry: dict, lang: str, *, show_gif: bool = False) -> str:
    title = clip(title_for(entry, lang) or entry.get("title") or "Untitled", 120)
    primary = clip(description_for(entry, lang))
    other_raw = entry.get("description_en") if lang == "zh" else entry.get("description_zh")
    other = clip(other_raw or "")
    if other == primary:
        other = ""
    url = work_url(entry, lang)
    handle = (entry.get("author_handle") or "unknown").lstrip("@")
    author_url = entry.get("author_url") or ""
    preview = entry.get("preview") or ""
    image = card_image(entry, preview, show_gif)
    badge = render_play_badge(entry, lang, url)
    parts = [f'<a id="{html_text(entry["id"])}"></a>']
    if image:
        parts.append(
            f'<a href="{html_url(url)}"><img src="{html_url(image)}" width="240" alt="{html_text(title)}"></a>'
        )
        parts.append(f"<br>{badge}<br>" if badge else "<br>")
    else:
        missing = "无静帧预览" if lang == "zh" else "No still preview"
        parts.append(f"<p><em>{missing}</em></p>")
        if badge:
            parts.append(f"{badge}<br>")
    parts.append(f'<b><a href="{html_url(url)}">{html_text(title)}</a></b><br>')
    if primary:
        parts.append(f"{html_text(primary)}<br>")
    if other:
        parts.append(f"<sub>{html_text(other)}</sub><br>")
    if author_url:
        parts.append(f'<a href="{html_url(author_url)}">@{html_text(handle)}</a>')
    else:
        parts.append(f"@{html_text(handle)}")
    links: list[str] = []
    post = "原帖" if lang == "zh" else "Post"
    links.append(f'<a href="{html_url(url)}">{post}</a>')
    if entry.get("demo_url"):
        demo = "演示" if lang == "zh" else "Demo"
        links.append(f'<a href="{html_url(entry["demo_url"])}">{demo}</a>')
    video = direct_video_url(entry)
    if video and video != url:
        label = "视频" if lang == "zh" else "Video"
        links.append(f'<a href="{html_url(video)}">{label}</a>')
    elif preview.startswith("https://") and not is_image_preview(preview):
        label = "视频" if lang == "zh" else "Video"
        links.append(f'<a href="{html_url(preview)}">{label}</a>')
    if entry.get("date"):
        links.append(html_text(entry["date"]))
    parts.append("<br>" + " · ".join(links))
    prompt = (entry.get("prompt") or "").strip().replace("</details>", "")
    if prompt:
        label = "提示词" if lang == "zh" else "Prompt"
        parts.append(
            f"<details><summary>{label}</summary><p>{html_text(prompt)}</p></details>"
        )
    return "\n".join(parts)


def render_table(entries: list[dict], lang: str, *, show_gif: bool = False) -> str:
    if not entries:
        return "_Add yours._" if lang == "en" else "_等你来加。_"
    rows: list[str] = ["<table>"]
    for start in range(0, len(entries), COLUMNS):
        rows.append("<tr>")
        group = entries[start : start + COLUMNS]
        for entry in group:
            rows.append(
                f'<td width="33%" valign="top">\n{render_card(entry, lang, show_gif=show_gif)}\n</td>'
            )
        for _empty in range(COLUMNS - len(group)):
            rows.append('<td width="33%" valign="top"></td>')
        rows.append("</tr>")
    rows.append("</table>")
    return "\n".join(rows)


def render_category_block(entries: list[dict], category_id: str, lang: str) -> str:
    chosen = entries_for_category(entries, category_id)
    featured = featured_cards(chosen)
    title = heading(category_id, lang)
    topic = category_id in {
        "use-cases",
        "prompts",
        "tutorials",
        "benchmarks",
        "comparisons",
        "tools",
        "official",
        "community",
    }
    lines = [
        f'<a id="{category_id}"></a>',
        "",
        f"## {title}" if topic else f"### {title}",
        "",
        section_blurb(category_id, lang, len(chosen), shown=len(featured)),
        "",
        render_table(featured, lang, show_gif=True),
        "",
    ]
    full = f"works/{page_filename(category_id, lang, 1)}"
    if lang == "zh":
        lines.append(f"[全部 {len(chosen)} 条]({full})")
    else:
        lines.append(f"[All {len(chosen)}]({full})")
    return "\n".join(lines).rstrip()


def render_toc(lang: str) -> str:
    lines = ["<a id=\"contents\"></a>", "", "## 目录" if lang == "zh" else "## Contents", ""]
    what = "GPT-6.3 Astra 是什么" if lang == "zh" else "What is GPT-6.3 Astra"
    entry = "条目格式" if lang == "zh" else "Entry format"
    lines.append(f"- [{what}](#what-is-gpt-6-3-astra)")
    lines.append(f"- [{entry}](#entry-format)")
    show = "作品" if lang == "zh" else "Showcase"
    lines.append(f"- [{show}](#showcase)")
    for category_id, english, chinese, group in CATEGORIES:
        if group != "showcase":
            continue
        label = chinese if lang == "zh" else english
        lines.append(f"  - [{label}](#{category_id})")
    for category_id, english, chinese, group in CATEGORIES:
        if group == "showcase":
            continue
        label = chinese if lang == "zh" else english
        lines.append(f"- [{label}](#{category_id})")
    api = "如何通过 API 调用" if lang == "zh" else "How to use GPT-6.3 Astra via API"
    contributing = "贡献" if lang == "zh" else "Contributing"
    license_label = "许可证" if lang == "zh" else "License"
    lines.append(f"- [{api}](#api)")
    lines.append(f"- [{contributing}](#contributing)")
    lines.append(f"- [{license_label}](#license)")
    return "\n".join(lines)


def render_showcase(entries: list[dict], lang: str) -> str:
    title = "作品" if lang == "zh" else "Showcase"
    parts = [
        "<a id=\"showcase\"></a>",
        "",
        f"## {title}",
        "",
        section_blurb("showcase", lang, 0),
        "",
    ]
    for category_id, _english, _chinese, group in CATEGORIES:
        if group != "showcase":
            continue
        parts.append(render_category_block(entries, category_id, lang))
        parts.append("")
    return "\n".join(parts).rstrip()


def render_topics(entries: list[dict], lang: str) -> str:
    parts = []
    for category_id, _english, _chinese, group in CATEGORIES:
        if group == "showcase":
            continue
        parts.append(render_category_block(entries, category_id, lang))
        parts.append("")
    return "\n".join(parts).rstrip()


def header(lang: str) -> str:
    if lang == "zh":
        return "\n".join(
            [
                "# Awesome GPT-6.3 Astra",
                "",
                "[![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)",
                "[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](LICENSE)",
                "[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.zh-CN.md)",
                "[![Last commit](https://img.shields.io/github/last-commit/cnych/awesome-gpt-6.3-astra)](https://github.com/cnych/awesome-gpt-6.3-astra/commits/main)",
                "",
                "精选 OpenAI GPT-6.3 Astra（`gpt-6.3-astra`）的作品、提示词、教程和 API 示例，英文与简体中文同步维护。",
                "",
                "[English](README.md) · **简体中文**",
            ]
        )
    return "\n".join(
        [
            "# Awesome GPT-6.3 Astra",
            "",
            "[![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)",
            "[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](LICENSE)",
            "[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)",
            "[![Last commit](https://img.shields.io/github/last-commit/cnych/awesome-gpt-6.3-astra)](https://github.com/cnych/awesome-gpt-6.3-astra/commits/main)",
            "",
            "A curated bilingual list of works, prompts, tutorials, and API examples for OpenAI's GPT-6.3 Astra (`gpt-6.3-astra`).",
            "",
            "**English** · [简体中文](README.zh-CN.md)",
        ]
    )


def render_readme(entries: list[dict], lang: str) -> str:
    body_name = "body.zh-CN.md" if lang == "zh" else "body.en.md"
    back_name = "back.zh-CN.md" if lang == "zh" else "back.en.md"
    body = (TEMPLATES / body_name).read_text(encoding="utf-8").strip()
    back = (TEMPLATES / back_name).read_text(encoding="utf-8").strip()
    parts = [
        header(lang),
        "",
        render_toc(lang),
        "",
        body,
        "",
        render_showcase(entries, lang),
        "",
        render_topics(entries, lang),
        "",
        back,
        "",
    ]
    return "\n".join(parts)


def pager(category_id: str, lang: str, page_index: int, page_count: int) -> str:
    if page_count <= 1:
        return ""
    other = "en" if lang == "zh" else "zh"
    bits: list[str] = []
    if page_index > 1:
        label = "上一页" if lang == "zh" else "Previous"
        bits.append(f"[{label}]({page_filename(category_id, lang, page_index - 1)})")
    page_label = f"{page_index} / {page_count}"
    bits.append(page_label)
    if page_index < page_count:
        label = "下一页" if lang == "zh" else "Next"
        bits.append(f"[{label}]({page_filename(category_id, lang, page_index + 1)})")
    switch = "English" if lang == "zh" else "简体中文"
    bits.append(f"[{switch}]({page_filename(category_id, other, page_index)})")
    return " · ".join(bits)


def render_category_pages(entries: list[dict], category_id: str, lang: str) -> dict[Path, str]:
    chosen = entries_for_category(entries, category_id)
    pages = chunks(chosen, PAGE_SIZE)
    title = heading(category_id, lang)
    home = "../README.zh-CN.md" if lang == "zh" else "../README.md"
    home_label = "返回清单" if lang == "zh" else "Back to the list"
    files: dict[Path, str] = {}
    for page_index, page_entries in enumerate(pages, start=1):
        nav = pager(category_id, lang, page_index, len(pages))
        count_line = (
            f"共 {len(chosen)} 条。本页 {len(page_entries)} 条。"
            if lang == "zh"
            else f"{len(chosen)} works. This page shows {len(page_entries)}."
        )
        lines = [
            f"# {title}",
            "",
            f"[{home_label}]({home})",
            "",
            section_blurb(category_id, lang, len(chosen)),
            "",
            count_line,
        ]
        if nav:
            lines.extend(["", nav])
        lines.extend(["", render_table(page_entries, lang)])
        if nav:
            lines.extend(["", nav])
        lines.append("")
        files[WORKS_DIR / page_filename(category_id, lang, page_index)] = "\n".join(lines)
    return files


def render_index(entries: list[dict], lang: str) -> str:
    title = "分类" if lang == "zh" else "Categories"
    home = "../README.zh-CN.md" if lang == "zh" else "../README.md"
    lines = [f"# {title}", "", f"[README]({home})", ""]
    for category_id, english, chinese, _group in CATEGORIES:
        label = chinese if lang == "zh" else english
        chosen = entries_for_category(entries, category_id)
        page_count = max(1, (len(chosen) + PAGE_SIZE - 1) // PAGE_SIZE) if chosen else 1
        name = page_filename(category_id, lang, 1)
        if page_count > 1:
            note = f"{len(chosen)}，{page_count} 页" if lang == "zh" else f"{len(chosen)}, {page_count} pages"
        else:
            note = str(len(chosen))
        lines.append(f"- [{label}]({name}) ({note})")
    lines.append("")
    return "\n".join(lines)


def generated_files(entries: list[dict]) -> dict[Path, str]:
    files = {
        README_EN: render_readme(entries, "en"),
        README_ZH: render_readme(entries, "zh"),
        WORKS_DIR / "README.md": render_index(entries, "en"),
        WORKS_DIR / "README.zh-CN.md": render_index(entries, "zh"),
    }
    for category_id, _english, _chinese, _group in CATEGORIES:
        files.update(render_category_pages(entries, category_id, "en"))
        files.update(render_category_pages(entries, category_id, "zh"))
    return files


def forbid(text: str, path: Path) -> list[str]:
    problems = []
    for token in FORBIDDEN:
        if token in text:
            problems.append(f"{path} contains {token!r}")
    return problems


def stale_work_pages(files: dict[Path, str]) -> list[Path]:
    if not WORKS_DIR.exists():
        return []
    keep = {path.resolve() for path in files if path.parent == WORKS_DIR}
    return [path for path in WORKS_DIR.glob("*.md") if path.resolve() not in keep]


def write_or_check(files: dict[Path, str], check: bool) -> int:
    problems: list[str] = []
    largest = 0
    largest_path = ""
    for path, text in files.items():
        problems.extend(forbid(text, path))
        size = len(text.encode("utf-8"))
        if size > largest:
            largest = size
            largest_path = str(path.relative_to(ROOT))
        if size > 450_000:
            problems.append(f"{path.relative_to(ROOT)} is {size} bytes, over the 450 KB page budget")
        if check:
            try:
                current = path.read_text(encoding="utf-8")
            except OSError:
                current = None
            if current != text:
                problems.append(f"out of date: {path.relative_to(ROOT)}")
    for path in stale_work_pages(files):
        problems.append(f"stale generated file: {path.relative_to(ROOT)}")
    if problems and check:
        print("\n".join(problems), file=sys.stderr)
        return 1
    if problems and not check:
        # Size and content problems are about the new text. Stale files are removed
        # only when the new pages themselves are within budget.
        real = [item for item in problems if not item.startswith("stale generated file:")]
        if real:
            print("\n".join(real), file=sys.stderr)
            return 1
    if not check:
        for path in stale_work_pages(files):
            path.unlink()
        for path, text in files.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    action = "OK" if check else "Wrote"
    print(f"{action} {len(files)} files from {DATA_PATH.relative_to(ROOT)}; largest {largest_path} {largest} bytes")
    return 0


def main() -> int:
    check = "--check" in sys.argv
    entries = load_entries()
    return write_or_check(generated_files(entries), check)


if __name__ == "__main__":
    raise SystemExit(main())
