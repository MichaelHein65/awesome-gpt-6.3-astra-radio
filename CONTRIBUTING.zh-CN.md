# 贡献指南

[English](CONTRIBUTING.md) · [简体中文](CONTRIBUTING.zh-CN.md)

这份清单是双语的。人读生成出来的页面。目录在 [data/works.jsonl](data/works.jsonl)。不要手改生成的列表。

添加一条并重新生成：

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
  --prompt "可选的提示词" \
  --preview "https://example.com/preview.jpg" \
  --date 2026-12-15
```

`scripts/add-entry` 是同一条命令。分类：`websites-ui`、`games`、`3d-webgl`、`animation-video`、`dataviz`、`agents-automation`、`creative-coding`、`use-cases`、`prompts`、`tutorials`、`benchmarks`、`comparisons`、`tools`、`official`、`community`。

`--preview` 是静帧地址。必须是 https、放在作者自己的主机上，并且是图片（jpg、png、gif 或 webp）。直接视频文件放在 `--video-url`：https，以 `.mp4`、`.webm`、`.mov` 或 `.m4v` 结尾。如果把这个文件填进 `--preview`，命令会抄到 `video_url`。没有图片的条目用文字占位，不会编一张图。`--preview-gif` 可选。新条目不要填。要填的话，值必须是 `assets/previews/<id>.gif`，而且文件已经在仓库里。没有 GIF 的新条目照常显示。这条命令会拒绝 NSFW 文本和重复网址，然后重写 [README.md](README.md)、[README.zh-CN.md](README.zh-CN.md) 和 `works/`。

## 收什么

两类条目：

1. **作品。** 有人用 GPT-6.3 Astra 做出来的东西：网站、游戏、场景、影像、可视化、智能体等。公开页面或作者本人的跟帖必须写明是 GPT-6.3 Astra 做的。GPT-6、6.1、6.2，或没点名的模型，不算。
2. **资料。** 专门讲 GPT-6.3 Astra 的教程、工具、基准、对比或新闻。OpenAI 官方页面可以收。

每条都要满足：

- 作品本身的网址公开可打开，不需要登录才能看到正文。作者主页需要登录没关系，作品不行。
- 作者署名：名字，加上作者确实在用的主页。
- 一句话说明这是什么。自己写。不要把作者的配文原样当成我们的说明，也不要编播放量、价格或耗时。
- 不重复。添加命令会拒绝 `data/works.jsonl` 里已经有的网址。
- 不收 NSFW、违法内容，或以骚扰某人为目的的内容。这类会直接删。

静帧留在作者自己的主机上，完整视频也留在那里。视频卡片有一个 ▶。`video_url` 是直接视频文件时，点它打开原视频，否则打开原帖。README 每个分类的精选最多 9 条，两种语言一样；`preview_gif` 有值而且 `assets/previews/<id>.gif` 存在时，精选卡用这段短 GIF 代替静帧。分类页仍是静帧加 ▶。GIF 大约 3 到 4 秒、宽约 320 像素，从作者自己的视频截出来，截的那条 mp4 记在 `video_url`。维护者用 `python3 scripts/make_featured_gifs.py` 更新这些 GIF。视频下不下来就保持静帧，不会编一段画面。不要把别人的整段视频传进仓库。作者要求下架，条目和 GIF 一起撤。

## 条目格式

生成器会把下面这种格式写进两种语言。锚点 id 保持英文，这样两种语言可以共用同一个链接。

```text
- [标题](https://example.com/work) by [@作者](https://github.com/author) — 一句话说明这是什么。[提示词](https://example.com/work#prompt)
```

`[提示词](...)` 可以不写。没有公开提示词就整段省掉。不要留一个空链接。

预览可选，放在下一行，缩进两个空格。只热链：

```text
  ![预览的简短说明](https://example.com/preview.gif)
```

作品本身就带一段很短的调用时，可以加 API 示例。不要写密钥。

```text
  <details>
  <summary>API 示例</summary>

  ```bash
  curl https://api.openai.com/v1/responses \
    -H "Authorization: Bearer $OPENAI_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"model":"gpt-6.3-astra","input":"..."}'
  ```

  </details>
```

机构没有个人账号时，去掉 `@`，链到机构：`by [OpenAI](https://openai.com)`。

## 怎么提交

**Issue。** 在 GitHub 上选 **Submit a work / 提交作品**。表单要标题、网址、作者、分类，提示词和预览地址可选。

**失效链接。** 选 **Report a broken link / 报告失效链接**。

**Pull request。** 跑添加命令，或改 `data/works.jsonl` 后执行 `python3 scripts/build_readme.py`。目录和生成的页面一起提交。分类锚点：

| 分类 | 锚点 |
| --- | --- |
| 网站与界面 | `#showcase-websites` |
| 游戏 | `#showcase-games` |
| 3D 与 WebGL | `#showcase-3d` |
| 动画与视频 | `#showcase-animation` |
| 数据可视化 | `#showcase-dataviz` |
| 智能体与自动化 | `#showcase-agents` |
| 创意编程 | `#showcase-creative-coding` |
| 使用场景 | `#use-cases` |
| 提示词 | `#prompts` |
| 教程与指南 | `#tutorials` |
| 基准与评测 | `#benchmarks` |
| 对比 | `#comparisons` |
| 工具与集成 | `#tools` |
| 官方资料 | `#official` |
| 社区与动态 | `#community` |

命令里的分类 id 就是不带 `#` 的锚点。`--title-zh` 和 `--description-zh` 可以不填。不填中文时，中文页面这条会回退到英文。

## 审阅

维护者会打开网址，核对作者是否属实，说明是不是从别的清单整段抄来的，以及两种语言是否对齐。链接检查在 pull request 上跑，每周一也跑一次。它会重试，把超时当成暂时故障，但持续的 404 仍会让检查失败。见 [.github/workflows/links.yml](.github/workflows/links.yml)。

[awesome-lint](https://github.com/sindresorhus/awesome-lint) 不作为 CI。那个工具要求 `- [名称](网址) - 说明。` 本清单的一行里要有作者和可选的提示词，这是格式本身要的。Awesome 徽章仍然指向 [awesome 清单](https://github.com/sindresorhus/awesome)。
