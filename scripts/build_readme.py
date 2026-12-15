#!/usr/bin/env python3
"""Generate README files and per-category pages from data/works.jsonl."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from catalog import (  # noqa: E402
    CATEGORIES,
    DATA_PATH,
    EMBEDDED_PREVIEWS,
    FEATURED_COUNT,
    ROOT,
    VISUAL_CATEGORIES,
    WORKS_DIR,
    entries_for_category,
    link_text,
    load_entries,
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


def page_name(category_id: str, lang: str) -> str:
    if lang == "zh":
        return f"works/{category_id}.zh-CN.md"
    return f"works/{category_id}.md"


def render_entry(entry: dict, lang: str, *, embed_preview: bool, prompt_target: str) -> str:
    title = link_text(title_for(entry, lang))
    description = link_text(description_for(entry, lang))
    handle = (entry.get("author_handle") or "unknown").lstrip("@")
    author_url = entry.get("author_url") or ""
    author = f"[@{handle}]({author_url})" if author_url else f"@{handle}"
    url = entry["url_zh"] if lang == "zh" and entry.get("url_zh") else entry["url"]
    line = f"- [{title}]({url}) by {author} — {description}"
    if entry.get("date"):
        line += f" ({entry['date']})"
    extras: list[str] = []
    if entry.get("prompt") and prompt_target:
        label = "提示词" if lang == "zh" else "Prompt"
        extras.append(f"[{label}]({prompt_target})")
    if entry.get("demo_url"):
        label = "演示" if lang == "zh" else "Demo"
        extras.append(f"[{label}]({entry['demo_url']})")
    if entry.get("preview") and not embed_preview:
        label = "预览" if lang == "zh" else "Preview"
        extras.append(f"[{label}]({entry['preview']})")
    if extras:
        line += " " + " ".join(extras)
    blocks = [line]
    if embed_preview and entry.get("preview"):
        blocks.append("")
        blocks.append(f"  ![{title}]({entry['preview']})")
    return "\n".join(blocks)


def render_full_entry(entry: dict, lang: str) -> str:
    body = render_entry(entry, lang, embed_preview=False, prompt_target=f"#{entry['id']}" if entry.get("prompt") else "")
    if not entry.get("prompt"):
        return body
    label = "提示词" if lang == "zh" else "Prompt"
    prompt = entry["prompt"].replace("</details>", "")
    prompt_lines = "\n".join(f"  {line}" if line else "" for line in prompt.splitlines())
    return "\n".join(
        [
            f"<a id=\"{entry['id']}\"></a>",
            "",
            body,
            "",
            "  <details>",
            f"  <summary>{label}</summary>",
            "",
            prompt_lines,
            "",
            "  </details>",
        ]
    )


RESOURCE_FIRST = {"official", "tutorials", "tools", "benchmarks", "community"}


def featured_slice(chosen: list[dict], category_id: str) -> list[dict]:
    if category_id in RESOURCE_FIRST:
        resources = [entry for entry in chosen if entry.get("kind") == "resource"]
        works = [entry for entry in chosen if entry.get("kind") != "resource"]
        return resources[:20] + works[:3]
    return chosen[:FEATURED_COUNT]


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


def render_category_block(entries: list[dict], category_id: str, lang: str) -> str:
    chosen = entries_for_category(entries, category_id)
    featured = featured_slice(chosen, category_id)
    title = heading(category_id, lang)
    lines = [
        f"<a id=\"{category_id}\"></a>",
        "",
        f"### {title}" if category_id not in {"use-cases", "prompts", "tutorials", "benchmarks", "comparisons", "tools", "official", "community"} else f"## {title}",
        "",
        section_blurb(category_id, lang, len(chosen), shown=len(featured)),
        "",
    ]
    if not chosen:
        more = "见 [CONTRIBUTING.zh-CN.md](CONTRIBUTING.zh-CN.md)。" if lang == "zh" else "See [CONTRIBUTING.md](CONTRIBUTING.md)."
        empty = "_等你来加。_" if lang == "zh" else "_Add yours._"
        lines.append(f"- {empty} {more}")
        return "\n".join(lines)
    visual = category_id in VISUAL_CATEGORIES
    for index, entry in enumerate(featured):
        target = page_name(category_id, lang) + f"#{entry['id']}"
        lines.append(
            render_entry(
                entry,
                lang,
                embed_preview=visual and index < EMBEDDED_PREVIEWS and bool(entry.get("preview")),
                prompt_target=target if entry.get("prompt") else "",
            )
        )
        lines.append("")
    full = page_name(category_id, lang)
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


def render_category_page(entries: list[dict], category_id: str, lang: str) -> str:
    chosen = entries_for_category(entries, category_id)
    title = heading(category_id, lang)
    other = page_name(category_id, "en" if lang == "zh" else "zh")
    other_label = "English" if lang == "zh" else "简体中文"
    home = "../README.zh-CN.md" if lang == "zh" else "../README.md"
    home_label = "返回清单" if lang == "zh" else "Back to the list"
    lines = [
        f"# {title}",
        "",
        f"[{other_label}]({Path(other).name}) · [{home_label}]({home})",
        "",
        section_blurb(category_id, lang, len(chosen)),
        "",
    ]
    if not chosen:
        lines.append("_Add yours._" if lang == "en" else "_等你来加。_")
    for entry in chosen:
        lines.append(render_full_entry(entry, lang))
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_index(entries: list[dict], lang: str) -> str:
    title = "分类" if lang == "zh" else "Categories"
    home = "../README.zh-CN.md" if lang == "zh" else "../README.md"
    lines = [f"# {title}", "", f"[README]({home})", ""]
    for category_id, english, chinese, _group in CATEGORIES:
        label = chinese if lang == "zh" else english
        count = len(entries_for_category(entries, category_id))
        lines.append(f"- [{label}]({Path(page_name(category_id, lang)).name}) ({count})")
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
        files[ROOT / page_name(category_id, "en")] = render_category_page(entries, category_id, "en")
        files[ROOT / page_name(category_id, "zh")] = render_category_page(entries, category_id, "zh")
    return files


def forbid(text: str, path: Path) -> list[str]:
    problems = []
    for token in FORBIDDEN:
        if token in text:
            problems.append(f"{path} contains {token!r}")
    return problems


def write_or_check(files: dict[Path, str], check: bool) -> int:
    problems: list[str] = []
    for path, text in files.items():
        problems.extend(forbid(text, path))
        if check:
            try:
                current = path.read_text(encoding="utf-8")
            except OSError:
                current = None
            if current != text:
                problems.append(f"out of date: {path.relative_to(ROOT)}")
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    action = "OK" if check else "Wrote"
    print(f"{action} {len(files)} files from {DATA_PATH.relative_to(ROOT)}")
    return 0


def main() -> int:
    check = "--check" in sys.argv
    entries = load_entries()
    return write_or_check(generated_files(entries), check)


if __name__ == "__main__":
    raise SystemExit(main())
