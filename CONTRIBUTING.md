# Contributing

[English](CONTRIBUTING.md) · [简体中文](CONTRIBUTING.zh-CN.md)

This list is bilingual. People read the generated pages. The catalog is [data/works.jsonl](data/works.jsonl). Do not edit the generated lists by hand.

Add one entry and rebuild:

```bash
python3 scripts/add_entry.py \
  --title "Short title" \
  --title-zh "短标题" \
  --url "https://x.com/name/status/123" \
  --author name \
  --author-url "https://x.com/name" \
  --category animation-video \
  --description-en "One sentence on what it is." \
  --description-zh "一句话说明。" \
  --prompt "Optional prompt text" \
  --preview "https://example.com/preview.jpg" \
  --date 2026-12-15
```

`scripts/add-entry` is the same command. Categories: `websites-ui`, `games`, `3d-webgl`, `animation-video`, `dataviz`, `agents-automation`, `creative-coding`, `use-cases`, `prompts`, `tutorials`, `benchmarks`, `comparisons`, `tools`, `official`, `community`.

`--preview` is the still URL. It must be https, on the author's host, and an image (jpg, png, gif, or webp). Put a direct video file in `--video-url` instead: https, ending in `.mp4`, `.webm`, `.mov`, or `.m4v`. If that file is passed as `--preview`, the command copies it into `video_url`. Entries with no image get a text placeholder. `--preview-gif` is optional. Leave it out on a new entry. When you do pass it, the value has to be `assets/previews/<id>.gif` and that file has to already exist. A new entry with no GIF still renders. The command refuses NSFW text and duplicate URLs, then rewrites [README.md](README.md), [README.zh-CN.md](README.zh-CN.md), and `works/`.

## What we list

Two kinds of entries:

1. **Works.** Something a person made with GPT-6.3 Astra: a site, game, scene, film, visualization, agent, or similar. The public page, or the author's own follow-up, has to say GPT-6.3 Astra made it. GPT-6, 6.1, 6.2, or an unnamed model does not count.
2. **Resources.** A tutorial, tool, benchmark, comparison, or news post that is specifically about GPT-6.3 Astra. Official OpenAI pages are welcome.

Every entry needs all of the following:

- A public URL that loads without a login wall for the thing itself. A profile login is fine; the work must be viewable.
- Author credit: name and a profile URL the author actually uses.
- One sentence on what it is. Write it yourself. Do not paste the author's caption as if it were ours, and do not invent view counts, prices, or timings.
- No duplicate. The add command rejects a URL that is already in `data/works.jsonl`.
- Nothing NSFW, illegal, or that exists to harass a person. We remove those on sight.

Stills stay on the author's host. Full videos stay there too. A video card shows a ▶ control. It opens `video_url` when that field is a direct video file, and the original post otherwise. README featured cards, up to 9 in each category and in both languages, may show a short GIF from `assets/previews/<id>.gif` instead of the still when `preview_gif` is set and the file exists. Category pages keep the still and the ▶ control. The GIF is about 3 to 4 seconds and about 320 pixels wide, cut from the author's own video, and `video_url` records the mp4 that cut came from. Maintainers refresh those GIFs with `python3 scripts/make_featured_gifs.py`. The script leaves the still in place when the video cannot be downloaded, and it does not invent a clip. Do not upload someone else's full video. If the author asks us to take an entry down, we take the entry down, including its GIF.

## Entry format

The generator writes this shape into both languages. Anchor ids stay in English so the two files share links.

```text
- [Title](https://example.com/work) by [@author](https://github.com/author) — One sentence on what it is. [Prompt](https://example.com/work#prompt)
```

The `[Prompt](...)` link is optional. Omit it when there is no public prompt. Do not write "Prompt" with an empty link.

Optional preview, on the next line, indented two spaces. Hotlink only:

```text
  ![Short description of the preview](https://example.com/preview.gif)
```

Optional API example, when a short call is part of the work. No keys.

```text
  <details>
  <summary>API example</summary>

  ```bash
  curl https://api.openai.com/v1/responses \
    -H "Authorization: Bearer $OPENAI_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"model":"gpt-6.3-astra","input":"..."}'
  ```

  </details>
```

For an organization with no personal handle, drop the `@` and link the org: `by [OpenAI](https://openai.com)`.

## How to suggest one

**Issue.** On GitHub, choose **Submit a work**. The form asks for title, URL, author, category, an optional prompt, and an optional preview URL.

**Broken link.** Choose **Report a broken link**.

**Pull request.** Run the add command, or edit `data/works.jsonl` and run `python3 scripts/build_readme.py`. Commit the catalog and the generated pages together. Category anchors:

| Section | Anchor |
| --- | --- |
| Websites & UI | `#showcase-websites` |
| Games | `#showcase-games` |
| 3D & WebGL | `#showcase-3d` |
| Animation & Video | `#showcase-animation` |
| Data viz | `#showcase-dataviz` |
| Agents & Automation | `#showcase-agents` |
| Creative coding | `#showcase-creative-coding` |
| Use Cases | `#use-cases` |
| Prompts | `#prompts` |
| Tutorials & Guides | `#tutorials` |
| Benchmarks & Evaluations | `#benchmarks` |
| Comparisons | `#comparisons` |
| Tools & Integrations | `#tools` |
| Official Resources | `#official` |
| Community & News | `#community` |

The category id in the command is the anchor without `#`. `--title-zh` and `--description-zh` are optional. When you omit the Chinese text, the Chinese page falls back to English for that entry.

## Review

A maintainer checks that the URL loads, the author is real, the description is not copied wholesale from another list, and the two languages match. Link check runs on pull requests and every Monday. It retries, treats timeouts as transient, and still fails on a lasting 404. See [.github/workflows/links.yml](.github/workflows/links.yml).

[awesome-lint](https://github.com/sindresorhus/awesome-lint) is not a CI check. That tool wants `- [Name](url) - Description.` This list keeps the author and the optional prompt in the line, which is the point of the format. The Awesome badge still points at the [awesome list](https://github.com/sindresorhus/awesome).
