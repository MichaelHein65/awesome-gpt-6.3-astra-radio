# Awesome GPT-6.3 Astra

[![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.zh-CN.md)
[![Last commit](https://img.shields.io/github/last-commit/cnych/awesome-gpt-6.3-astra)](https://github.com/cnych/awesome-gpt-6.3-astra/commits/main)

精选 OpenAI GPT-6.3 Astra（`gpt-6.3-astra`）的作品、提示词、教程和 API 示例，英文与简体中文同步维护。

[English](README.md) · **简体中文**

<a id="contents"></a>

## 目录

- [GPT-6.3 Astra 是什么](#what-is-gpt-6-3-astra)
- [条目格式](#entry-format)
- [作品](#showcase)
  - [网站与界面](#websites-ui)
  - [游戏](#games)
  - [3D 与 WebGL](#3d-webgl)
  - [动画与视频](#animation-video)
  - [数据可视化](#dataviz)
  - [智能体与自动化](#agents-automation)
  - [创意编程](#creative-coding)
- [使用场景](#use-cases)
- [提示词](#prompts)
- [教程与指南](#tutorials)
- [基准与评测](#benchmarks)
- [对比](#comparisons)
- [工具与集成](#tools)
- [官方资料](#official)
- [社区与动态](#community)
- [如何通过 API 调用](#api)
- [贡献](#contributing)
- [许可证](#license)

<a id="what-is-gpt-6-3-astra"></a>

## GPT-6.3 Astra 是什么

GPT-6.3 Astra 是 OpenAI 面向硬任务的旗舰模型。[模型页](https://developers.openai.com/api/docs/models/gpt-6.3-astra)把它写成用于复杂编程、视觉设计和研究的推理模型：能跟上项目既有写法，自己检查结果，检查失败就换一条路再试。API 模型 id 是 `gpt-6.3-astra`。

[发布说明](https://openai.com/zh-Hans-CN/index/introducing-gpt-6-3-astra/)写明，它会在 ChatGPT 和 Codex 里向 Plus、Pro、Business、Edu、Enterprise 推出，同时进入 API。同一篇文章介绍了持久模式（可以连续做几个小时，有时超过一天），以及直接理解音频和视频。[英文原文](https://openai.com/index/introducing-gpt-6-3-astra/)。

下表数字在 2026 年 12 月 15 日读自模型页。页面若和这里不一致，以页面为准，并欢迎提交修正。

| | |
| --- | --- |
| 模型 id | `gpt-6.3-astra` |
| 上下文窗口 | 1,050,000 tokens |
| 最大输入 | 922,000 tokens |
| 最大输出 | 128,000 tokens |
| 知识截止日期 | 2026 年 5 月 18 日 |
| 输入 | 文本、图像、音频 |
| 输出 | 文本 |
| 标准输入 | $8 / 1M tokens |
| 缓存输入 | $0.40 / 1M tokens |
| 标准输出 | $40 / 1M tokens |

同一页还写着：输入超过 272,000 tokens 时，整次请求按长上下文价格计费，输入 $16、缓存输入 $0.80、输出 $60（每 1M tokens）。Batch 是标准价的一半。Fast 模式是同一上下文长度下标准价的两倍。缓存写入另有标价，见该页。

同一页还写着：推理力度可以是 `low`、`medium`、`high`、`xhigh` 或 `max`；使用持久推理时不要设置力度。支持 Fast 模式，不支持 Ultrafast 模式，不支持微调。Responses API 的工具列表包括网页搜索、文件搜索、图像生成、代码解释器、计算机操作、MCP 和视频理解。Google Cloud 使用同一个模型 id。速率限制随用量档位变化。

[Using GPT-6.3](https://developers.openai.com/api/docs/guides/latest-model) 指南写明，这个模型不支持 Pro 模式和 Ultrafast 模式。安全说明见[系统卡](https://deploymentsafety.openai.com/gpt-6-3-astra)。

<a id="entry-format"></a>

## 条目格式

```text
- [标题](url) by [@作者](主页) — 一句话说明。[提示词](链接)
```

提示词可以不写。静帧预览必须是作者自己的图片地址。视频卡片带一个 ▶：目录里有直接视频文件时打开原视频，否则打开原帖。本页精选可能会用一段短 GIF 代替静帧，分类页仍用静帧。页面会把这些字段画成三列缩略图。完整规则见 [CONTRIBUTING.zh-CN.md](CONTRIBUTING.zh-CN.md)。

<a id="showcase"></a>

## 作品

能打开或能观看的作品。下面每个分类先列一批，完整列表在单独的页面。

<a id="websites-ui"></a>

### 网站与界面

网页、界面和前端。 这里先列 9 条，共 86 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="matteodotsui-561556"></a>
<a href="https://x.com/matteodotsui/status/2131776178218561556"><img src="assets/previews/matteodotsui-561556.gif" width="240" alt="玻璃质感的深色模式开关"></a>
<br><a href="https://video.twimg.com/amplify_video/2131776092750913537/vid/avc1/640x360/NDgYpk_lS3agIJi_.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/matteodotsui/status/2131776178218561556">玻璃质感的深色模式开关</a></b><br>
一个玻璃质感的深色模式切换开关，配有过渡动效，10 秒演示视频，作者用 GPT-6.3 Astra 做成。<br>
<sub>A dark mode switch with a glassy look and animated transition, shown in a 10-second clip; the author made it with GPT-6.3 Astra.</sub><br>
<a href="https://x.com/matteodotsui">@matteodotsui</a>
<br><a href="https://x.com/matteodotsui/status/2131776178218561556">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131776092750913537/vid/avc1/640x360/NDgYpk_lS3agIJi_.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="jaytel-738907"></a>
<a href="https://x.com/Jaytel/status/2131793906920738907"><img src="assets/previews/jaytel-738907.gif" width="240" alt="一次生成重建的 Airbnb iOS 应用"></a>
<br><a href="https://video.twimg.com/amplify_video/2131793141233487873/vid/avc1/720x1280/6cXwKo3--2x938tW.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/Jaytel/status/2131793906920738907">一次生成重建的 Airbnb iOS 应用</a></b><br>
一段 39 秒的演示，Airbnb iOS 应用被重建；作者说是 Persistent 模式一次生成、46 分钟、没开快速模式。<br>
<sub>A 39-second look at the Airbnb iOS app rebuilt; the author says it was one shot in Persistent mode, 46 minutes, no fast mode.</sub><br>
<a href="https://x.com/Jaytel">@Jaytel</a>
<br><a href="https://x.com/Jaytel/status/2131793906920738907">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131793141233487873/vid/avc1/720x1280/6cXwKo3--2x938tW.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="petergostev-349679"></a>
<a href="https://x.com/petergostev/status/2131482853779349679"><img src="assets/previews/petergostev-349679.gif" width="240" alt="630 种可复用的 C++ 视频风格"></a>
<br><a href="https://video.twimg.com/amplify_video/2131482538837188608/vid/avc1/632x360/6ZwWqwDkSabw7dK5.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/petergostev/status/2131482853779349679">630 种可复用的 C++ 视频风格</a></b><br>
一段 43 秒的介绍，网站和代码仓库里有 630 种可复用的风格，用来用 C++ 做视频，可让代理直接读取仓库。<br>
<sub>A 43-second tour of a site and repository with 630 reusable styles for making C++ videos with the model; you can point an agent at the repo.</sub><br>
<a href="https://x.com/petergostev">@petergostev</a>
<br><a href="https://x.com/petergostev/status/2131482853779349679">原帖</a> · <a href="https://github.com/petergpt/cpp-3d-styles">演示</a> · <a href="https://video.twimg.com/amplify_video/2131482538837188608/vid/avc1/632x360/6ZwWqwDkSabw7dK5.mp4">视频</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="notjazii-515461"></a>
<a href="https://x.com/notjazii/status/2131490904997515461"><img src="assets/previews/notjazii-515461.gif" width="240" alt="不用外部素材的 15 秒动效视频"></a>
<br><a href="https://video.twimg.com/amplify_video/2131489280434585601/vid/avc1/640x360/6fr7ztFq0iQYQ5Xg.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/notjazii/status/2131490904997515461">不用外部素材的 15 秒动效视频</a></b><br>
一段动效设计视频；作者说 xhigh 档约 15 分钟、API 花费 4.36 美元，没用外部素材或图像生成。<br>
<sub>A motion design video the author says took about 15 minutes on xhigh, cost $4.36 in API and used no external assets or image generation.</sub><br>
<a href="https://x.com/notjazii">@notjazii</a>
<br><a href="https://x.com/notjazii/status/2131490904997515461">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131489280434585601/vid/avc1/640x360/6fr7ztFq0iQYQ5Xg.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="amirhossein693-548196"></a>
<a href="https://x.com/amirhossein693/status/2131840301811548196"><img src="assets/previews/amirhossein693-548196.gif" width="240" alt="气垫船原理讲解网站及演示视频"></a>
<br><a href="https://video.twimg.com/amplify_video/2131839753582518273/vid/avc1/640x360/UbDlL4Ikh4MGfYaL.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/amirhossein693/status/2131840301811548196">气垫船原理讲解网站及演示视频</a></b><br>
一段 64 秒的演示，讲气垫船及其原理的网站，由五行提示做成，并生成竖版和横版演示视频。<br>
<sub>A 64-second look at a site about hovercraft and how they work, from a five-line prompt, plus vertical and horizontal demo videos.</sub><br>
<a href="https://x.com/amirhossein693">@amirhossein693</a>
<br><a href="https://x.com/amirhossein693/status/2131840301811548196">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131839753582518273/vid/avc1/640x360/UbDlL4Ikh4MGfYaL.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="hamidoai1-383337"></a>
<a href="https://x.com/HamidoAI1/status/2132739224537383337"><img src="assets/previews/hamidoai1-383337.gif" width="240" alt="酒店套房 3D 交互导览"></a>
<br><a href="https://video.twimg.com/amplify_video/2132739076021170176/vid/avc1/640x360/U5SuzXfOtsgIhBeX.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/HamidoAI1/status/2132739224537383337">酒店套房 3D 交互导览</a></b><br>
用 GPT 6.3 Astra 做的酒店套房 3D 交互式虚拟导览界面，提供 3D 总览模式，替代静态照片墙。<br>
<sub>An interactive 3D virtual tour interface for a hotel suite, built with GPT 6.3 Astra, with a 3D overview mode instead of static photo galleries.</sub><br>
<a href="https://x.com/HamidoAI1">@HamidoAI1</a>
<br><a href="https://x.com/HamidoAI1/status/2132739224537383337">原帖</a> · <a href="https://video.twimg.com/amplify_video/2132739076021170176/vid/avc1/640x360/U5SuzXfOtsgIhBeX.mp4">视频</a> · 2026-12-15
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="hamidoai1-384153"></a>
<a href="https://x.com/HamidoAI1/status/2132042244148384153"><img src="assets/previews/hamidoai1-384153.gif" width="240" alt="豪华地产主视觉概念"></a>
<br><a href="https://video.twimg.com/amplify_video/2132042091123322880/vid/avc1/640x360/SQmei--6RJpxLShX.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/HamidoAI1/status/2132042244148384153">豪华地产主视觉概念</a></b><br>
一段 20 秒的豪华地产主视觉概念，作者说不需要摄制组、渲染农场或前端开发周期。<br>
<sub>A 20-second hero concept for luxury real estate that the author says was made without a film crew, render farm or front-end sprint.</sub><br>
<a href="https://x.com/HamidoAI1">@HamidoAI1</a>
<br><a href="https://x.com/HamidoAI1/status/2132042244148384153">原帖</a> · <a href="https://video.twimg.com/amplify_video/2132042091123322880/vid/avc1/640x360/SQmei--6RJpxLShX.mp4">视频</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="imax-cinema-280497"></a>
<a href="https://x.com/IMAX_cinema/status/2131909783947280497"><img src="assets/previews/imax-cinema-280497.gif" width="240" alt="可探索 IMAX 影厅的网站"></a>
<br><a href="https://video.twimg.com/amplify_video/2131908736780529664/vid/avc1/720x1278/-lxQgJyF9bU-smyF.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/IMAX_cinema/status/2131909783947280497">可探索 IMAX 影厅的网站</a></b><br>
一段 17 秒演示，一个可探索 IMAX 影厅内部的网站，附演示链接。<br>
<sub>A 17-second look at a site for exploring the inside of an IMAX theatre. Demo linked.</sub><br>
<a href="https://x.com/IMAX_cinema">@IMAX_cinema</a>
<br><a href="https://x.com/IMAX_cinema/status/2131909783947280497">原帖</a> · <a href="https://imax-seat-view-jp.spicyadage9.chatgpt.site/">演示</a> · <a href="https://video.twimg.com/amplify_video/2131908736780529664/vid/avc1/720x1278/-lxQgJyF9bU-smyF.mp4">视频</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="adishj-212452"></a>
<a href="https://x.com/_adishj/status/2131587424883212452"><img src="assets/previews/adishj-212452.gif" width="240" alt="用 Motion 环境测试视觉设计"></a>
<br><a href="https://video.twimg.com/amplify_video/2131587368947982336/vid/avc1/640x360/nH9n4UQuTDjbeJXP.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/_adishj/status/2131587424883212452">用 Motion 环境测试视觉设计</a></b><br>
一段 14 秒设计作品，在 motion_so 环境里一句提示生成；作者说 Astra 在视觉设计上超过 Opus 5.5。<br>
<sub>A 14-second design from one prompt in the motion_so harness; the author says Astra beat Opus 5.5 on visual design.</sub><br>
<a href="https://x.com/_adishj">@_adishj</a>
<br><a href="https://x.com/_adishj/status/2131587424883212452">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131587368947982336/vid/avc1/640x360/nH9n4UQuTDjbeJXP.mp4">视频</a> · 2026-12-12
</td>
</tr>
</table>

[全部 86 条](works/websites-ui.zh-CN.md)

<a id="games"></a>

### 游戏

游戏和可玩的交互。 这里先列 9 条，共 361 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="aftershock-destruction-game"></a>
<a href="https://x.com/mattshumer_/status/2131474253505573013"><img src="assets/previews/aftershock-destruction-game.gif" width="240" alt="一句话做出的拆楼游戏"></a>
<br><a href="https://video.twimg.com/amplify_video/2131474037519921152/vid/avc1/684x360/FxjtgPMHxt0n-V3v.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/mattshumer_/status/2131474253505573013">一句话做出的拆楼游戏</a></b><br>
在浏览器里砸楼、看楼一块块塌下来的小游戏。作者说是 GPT-6.3 Astra 一次做成的，可以直接玩。<br>
<sub>A browser game where you wreck buildings and watch them come apart. The author says GPT-6.3 Astra made it in one go, and it is playable.</sub><br>
<a href="https://x.com/mattshumer_">@mattshumer_</a>
<br><a href="https://x.com/mattshumer_/status/2131474253505573013">原帖</a> · <a href="https://www.spawn.co/@mattshumer/aftershock">演示</a> · <a href="https://video.twimg.com/amplify_video/2131474037519921152/vid/avc1/684x360/FxjtgPMHxt0n-V3v.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="tokengremlin-576035"></a>
<a href="https://x.com/TokenGremlin/status/2131553197080576035"><img src="assets/previews/tokengremlin-576035.gif" width="240" alt="Sunwind，单个 HTML 文件里的 3D 世界"></a>
<br><a href="https://video.twimg.com/amplify_video/2131553070819446785/vid/avc1/640x360/ODMS5XSvWNsUYrhp.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/TokenGremlin/status/2131553197080576035">Sunwind，单个 HTML 文件里的 3D 世界</a></b><br>
Sunwind 是一个 3D 游戏世界，视频时长 51 秒；作者说耗时 1 小时 11 分钟。<br>
<sub>Sunwind is a 3D game world shown in a 51-second video; the author says it took 1 hour 11 minutes.</sub><br>
<a href="https://x.com/TokenGremlin">@TokenGremlin</a>
<br><a href="https://x.com/TokenGremlin/status/2131553197080576035">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131553070819446785/vid/avc1/640x360/ODMS5XSvWNsUYrhp.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="slopwater-underwater-game"></a>
<a href="https://x.com/theo/status/2131472985521607127"><img src="assets/previews/slopwater-underwater-game.gif" width="240" alt="Slopwater：能在浏览器里玩的水下探索游戏"></a>
<br><a href="https://video.twimg.com/amplify_video/2131472570616872960/vid/avc1/640x360/yel86r2P8S4605cI.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/theo/status/2131472985521607127">Slopwater：能在浏览器里玩的水下探索游戏</a></b><br>
一个在海底探索的 3D 游戏，作者拿它当自己之前「Fishslop」模型测试的升级版。浏览器里就能玩。<br>
<sub>A 3D game about exploring under the sea, made as a step up from the author's earlier “Fishslop” model test. It is live in the browser.</sub><br>
<a href="https://x.com/theo">@theo</a>
<br><a href="https://x.com/theo/status/2131472985521607127">原帖</a> · <a href="https://games.tslop.org/slopwater">演示</a> · <a href="https://video.twimg.com/amplify_video/2131472570616872960/vid/avc1/640x360/yel86r2P8S4605cI.mp4">视频</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="tokengremlin-784256"></a>
<a href="https://x.com/TokenGremlin/status/2131546330287784256"><img src="assets/previews/tokengremlin-784256.gif" width="240" alt="用 80 个 Blender 模型做的网页游戏"></a>
<br><a href="https://video.twimg.com/amplify_video/2131546136460537856/vid/avc1/640x360/GrZwaVs7fMhetdZg.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/TokenGremlin/status/2131546330287784256">用 80 个 Blender 模型做的网页游戏</a></b><br>
浏览器里的 Three.js 游戏，80 个模型由 Blender 里的 Python 脚本生成；作者说耗时 50 分钟、用掉 Pro 额度 2%，可试玩。<br>
<sub>A Three.js browser game whose 80 meshes came from Python scripts run in Blender; the author says it took 50 minutes and 2% of the Pro quota. Demo linked.</sub><br>
<a href="https://x.com/TokenGremlin">@TokenGremlin</a>
<br><a href="https://x.com/TokenGremlin/status/2131546330287784256">原帖</a> · <a href="https://blackrain-last-district-7gz.tokengremlin.chatgpt.site/">演示</a> · <a href="https://video.twimg.com/amplify_video/2131546136460537856/vid/avc1/640x360/GrZwaVs7fMhetdZg.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="tokengremlin-112460"></a>
<a href="https://x.com/TokenGremlin/status/2132062028676112460"><img src="assets/previews/tokengremlin-112460.gif" width="240" alt="开放世界赛车游戏变成赛博朋克城市"></a>
<br><a href="https://video.twimg.com/amplify_video/2132060914308296704/vid/avc1/640x360/Pv3rcppihIISW3Ul.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/TokenGremlin/status/2132062028676112460">开放世界赛车游戏变成赛博朋克城市</a></b><br>
用 Blender、Three.js 和 WebGPU 做的赛车游戏；作者说只用两句提示、耗时 1 小时 2 分钟、占 Pro 额度 3.6%。<br>
<sub>A racing game built with Python-generated Blender projects, Three.js and WebGPU; the author says two prompts, 1 hour 2 minutes and 3.6% of the Pro quota.</sub><br>
<a href="https://x.com/TokenGremlin">@TokenGremlin</a>
<br><a href="https://x.com/TokenGremlin/status/2132062028676112460">原帖</a> · <a href="https://video.twimg.com/amplify_video/2132060914308296704/vid/avc1/640x360/Pv3rcppihIISW3Ul.mp4">视频</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="linea-gt-racing-game"></a>
<a href="https://x.com/skirano/status/2131468244158726622"><img src="assets/previews/linea-gt-racing-game.gif" width="240" alt="一句提示词、做了 24 小时的赛车游戏"></a>
<br><a href="https://video.twimg.com/amplify_video/2131466621113769984/vid/avc1/640x360/0rZ_SZ2VcSVewmIg.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/skirano/status/2131468244158726622">一句提示词、做了 24 小时的赛车游戏</a></b><br>
一个叫 LINEA GT 的 3D 赛车游戏：有车库，赛道从雪地、峡谷到夜晚城市，有雨天、驾驶舱视角和进站。<br>
<sub>A 3D racing game called LINEA GT: a garage, circuits from snow to canyon to a night city, rain, a cockpit camera and pit stops.</sub><br>
<a href="https://x.com/skirano">@skirano</a>
<br><a href="https://x.com/skirano/status/2131468244158726622">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131466621113769984/vid/avc1/640x360/0rZ_SZ2VcSVewmIg.mp4">视频</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="frenchrapus-947186"></a>
<a href="https://x.com/FrenchRapUS/status/2131824202516947186"><img src="assets/previews/frenchrapus-947186.gif" width="240" alt="写实风格的未来版 GTA 式游戏"></a>
<br><a href="https://video.twimg.com/amplify_video/2131823855551262720/vid/avc1/650x360/sh1OUinxRyZSC6pt.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/FrenchRapUS/status/2131824202516947186">写实风格的未来版 GTA 式游戏</a></b><br>
一款写实风格、类似未来版 GTA 的游戏，78 秒视频展示。帖子说它用 GPT-6.3 Astra 在 12 小时内做成。<br>
<sub>A realistic video game set in a futuristic city in the spirit of GTA, shown in a 78-second video; the post says it was made in 12 hours with GPT-6.3 Astra.</sub><br>
<a href="https://x.com/FrenchRapUS">@FrenchRapUS</a>
<br><a href="https://x.com/FrenchRapUS/status/2131824202516947186">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131823855551262720/vid/avc1/650x360/sh1OUinxRyZSC6pt.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="tokengremlin-446770"></a>
<a href="https://x.com/TokenGremlin/status/2131539183445446770"><img src="assets/previews/tokengremlin-446770.gif" width="240" alt="Three.js 做的黑暗奇幻 RPG"></a>
<br><a href="https://video.twimg.com/amplify_video/2131538704523042816/vid/avc1/640x360/-7dSGkqg5E9K95Io.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/TokenGremlin/status/2131539183445446770">Three.js 做的黑暗奇幻 RPG</a></b><br>
黑暗奇幻 RPG，有哥特大教堂、积水庭院、巨像和披斗篷的铠甲骑士；用 Three.js 做成，部分素材来自 Blender。<br>
<sub>A dark fantasy RPG with a gothic cathedral, flooded courtyards, huge statues and an armored knight in a cape; built in Three.js, some assets in Blender.</sub><br>
<a href="https://x.com/TokenGremlin">@TokenGremlin</a>
<br><a href="https://x.com/TokenGremlin/status/2131539183445446770">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131538704523042816/vid/avc1/640x360/-7dSGkqg5E9K95Io.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="akakuma0219-945746"></a>
<a href="https://x.com/akakuma0219/status/2131561938668945746"><img src="assets/previews/akakuma0219-945746.gif" width="240" alt="Three.js 海盗船炮战游戏"></a>
<br><a href="https://video.twimg.com/amplify_video/2131561086994497536/vid/avc1/640x360/xvtwyqoAl0dOnjGy.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/akakuma0219/status/2131561938668945746">Three.js 海盗船炮战游戏</a></b><br>
一款海盗船互相开炮的 Three.js 游戏，来自一句话需求。作者说 20 分钟做成，只用代码，没用 Blender。<br>
<sub>A Three.js game in which pirate ships trade cannon fire, built from a one-line request; the author says it took 20 minutes, code only, no Blender.</sub><br>
<a href="https://x.com/akakuma0219">@akakuma0219</a>
<br><a href="https://x.com/akakuma0219/status/2131561938668945746">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131561086994497536/vid/avc1/640x360/xvtwyqoAl0dOnjGy.mp4">视频</a> · 2026-12-12
<details><summary>提示词</summary><p>海賊船で大砲で撃ち合うゲーム作って</p></details>
</td>
</tr>
</table>

[全部 361 条](works/games.zh-CN.md)

<a id="3d-webgl"></a>

### 3D 与 WebGL

三维场景、WebGL 和空间作品。 这里先列 9 条，共 564 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="xikhar-960467"></a>
<a href="https://x.com/xikhar/status/2131710174582960467"><img src="assets/previews/xikhar-960467.gif" width="240" alt="12 小时做成的 Unreal、fal、Blender 预览"></a>
<br><a href="https://video.twimg.com/amplify_video/2131709398519336960/vid/avc1/640x360/Zx8iwlKnhevR83AF.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/xikhar/status/2131710174582960467">12 小时做成的 Unreal、fal、Blender 预览</a></b><br>
一段 84 秒的视频，用 Unreal Engine、fal 和 Blender 做成，作者说花了 12 小时，帖子没说具体内容。<br>
<sub>An 84-second video built with Unreal Engine, fal and Blender; the author says it took 12 hours of work, and the post doesn't say what it shows.</sub><br>
<a href="https://x.com/xikhar">@xikhar</a>
<br><a href="https://x.com/xikhar/status/2131710174582960467">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131709398519336960/vid/avc1/640x360/Zx8iwlKnhevR83AF.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="sutro-baths-blender-6-3"></a>
<a href="https://x.com/sharifshameem/status/2131470229683548483"><img src="assets/previews/sutro-baths-blender-6-3.gif" width="240" alt="6.3 Astra 在 Blender 里复原旧金山苏特罗浴场"></a>
<br><a href="https://video.twimg.com/amplify_video/2131468268355637248/vid/avc1/640x360/aRFtmhIV9ueNHDaq.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/sharifshameem/status/2131470229683548483">6.3 Astra 在 Blender 里复原旧金山苏特罗浴场</a></b><br>
1966 年毁于大火的旧金山苏特罗浴场，在 Blender 里重新搭起来，做成一支 60 秒的 4K 漫游镜头。<br>
<sub>San Francisco's Sutro Baths, destroyed by fire in 1966, rebuilt as a Blender scene and shown in a 60-second 4K flythrough.</sub><br>
<a href="https://x.com/sharifshameem">@sharifshameem</a>
<br><a href="https://x.com/sharifshameem/status/2131470229683548483">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131468268355637248/vid/avc1/640x360/aRFtmhIV9ueNHDaq.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="dimillian-361417"></a>
<a href="https://x.com/Dimillian/status/2131676819099361417"><img src="assets/previews/dimillian-361417.gif" width="240" alt="Afterlight：浏览器里的全局光照演示"></a>
<br><a href="https://video.twimg.com/amplify_video/2131676259318939648/vid/avc1/640x360/st7AU-Tz7Phug9HC.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/Dimillian/status/2131676819099361417">Afterlight：浏览器里的全局光照演示</a></b><br>
一个能在浏览器里直接打开的实时全局光照演示，作者说它最初是一个从零写起的全局光照项目。<br>
<sub>A real-time global illumination demo you can open in a web browser; the author says it started as a clean-room global illumination build.</sub><br>
<a href="https://x.com/Dimillian">@Dimillian</a>
<br><a href="https://x.com/Dimillian/status/2131676819099361417">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131676259318939648/vid/avc1/640x360/st7AU-Tz7Phug9HC.mp4">视频</a> · 2026-12-12
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="norio-871262"></a>
<a href="https://x.com/norio/status/2131707015533871262"><img src="assets/previews/norio-871262.gif" width="240" alt="用 Three.js 搭的东京车站月台"></a>
<br><a href="https://video.twimg.com/amplify_video/2131705034618687488/vid/avc1/640x360/wix6EUPbb0M8ek09.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/norio/status/2131707015533871262">用 Three.js 搭的东京车站月台</a></b><br>
用 Three.js 搭出的东京车站月台场景。作者说开 max 档、第一条指令下去不到 40 分钟就一次做成，连演示视频都备好了。<br>
<sub>A Three.js scene of a Tokyo station platform; the author says Astra on max made it from the first instruction in under 40 minutes, video included.</sub><br>
<a href="https://x.com/norio">@norio</a>
<br><a href="https://x.com/norio/status/2131707015533871262">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131705034618687488/vid/avc1/640x360/wix6EUPbb0M8ek09.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="adrianabelarde-414464"></a>
<a href="https://x.com/adrianabelarde/status/2131606865507414464"><img src="assets/previews/adrianabelarde-414464.gif" width="240" alt="Garden House：户型图变 3D 房子"></a>
<br><a href="https://video.twimg.com/amplify_video/2131606757634183168/vid/avc1/706x360/PGR7BfO7i5PPTya_.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/adrianabelarde/status/2131606865507414464">Garden House：户型图变 3D 房子</a></b><br>
一段 42 秒的演示：Garden House 的平面户型图展开成一栋立体房屋。作者说是一次做成的。<br>
<sub>A 42-second demo in which the flat floor plan of the Garden House unfolds into a three-dimensional house; the author says it was made in one shot.</sub><br>
<a href="https://x.com/adrianabelarde">@adrianabelarde</a>
<br><a href="https://x.com/adrianabelarde/status/2131606865507414464">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131606757634183168/vid/avc1/706x360/PGR7BfO7i5PPTya_.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="krishnerkar-347304"></a>
<a href="https://x.com/krishnerkar/status/2131877531280347304"><img src="assets/previews/krishnerkar-347304.gif" width="240" alt="圣家堂 144 年建造过程延时影像"></a>
<br><a href="https://video.twimg.com/amplify_video/2131872402816765952/vid/avc1/640x360/7lprvWJzZKUgNf94.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/krishnerkar/status/2131877531280347304">圣家堂 144 年建造过程延时影像</a></b><br>
在 Blender 里建模的 2 分钟延时影像，重现圣家堂 144 年的建造。作者说只给了一个提示词，模型跑了 20 小时搜集档案和图纸。<br>
<sub>A 2-minute Blender timelapse of the Sagrada Família going up over 144 years; the author says one prompt led to a 20-hour run gathering archives and blueprints.</sub><br>
<a href="https://x.com/krishnerkar">@krishnerkar</a>
<br><a href="https://x.com/krishnerkar/status/2131877531280347304">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131872402816765952/vid/avc1/640x360/7lprvWJzZKUgNf94.mp4">视频</a> · 2026-12-12
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="kevin-t-ngo-820360"></a>
<a href="https://x.com/kevin_t_ngo/status/2132139799821820360"><img src="assets/previews/kevin-t-ngo-820360.gif" width="240" alt="Unreal、Blender、fal 合做的场景"></a>
<br><a href="https://video.twimg.com/amplify_video/2132138580537692160/vid/avc1/640x360/8YsPTId7RDwMEL7d.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/kevin_t_ngo/status/2132139799821820360">Unreal、Blender、fal 合做的场景</a></b><br>
一段 130 秒的作品，用 Unreal Engine、Blender 和 fal 制作，作者说花了 18 小时。<br>
<sub>A 130-second piece made with Unreal Engine, Blender and fal; the author says it took 18 hours.</sub><br>
<a href="https://x.com/kevin_t_ngo">@kevin_t_ngo</a>
<br><a href="https://x.com/kevin_t_ngo/status/2132139799821820360">原帖</a> · <a href="https://video.twimg.com/amplify_video/2132138580537692160/vid/avc1/640x360/8YsPTId7RDwMEL7d.mp4">视频</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="khazix0918-996911"></a>
<a href="https://x.com/Khazix0918/status/2131535183144996911"><img src="assets/previews/khazix0918-996911.gif" width="240" alt="《清明上河图》里的世界"></a>
<br><a href="https://video.twimg.com/amplify_video/2131534807645696000/vid/avc1/640x360/Rq9LDSY36Wfo512H.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/Khazix0918/status/2131535183144996911">《清明上河图》里的世界</a></b><br>
把名画《清明上河图》做成一个完整的世界，用 60 秒视频展示，作者说 GPT-6.3 Astra 花了 3 小时。<br>
<sub>The scroll painting Along the River During the Qingming Festival turned into a world of its own, shown in a 60-second video; the author says Astra took 3 hours.</sub><br>
<a href="https://x.com/Khazix0918">@Khazix0918</a>
<br><a href="https://x.com/Khazix0918/status/2131535183144996911">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131534807645696000/vid/avc1/640x360/Rq9LDSY36Wfo512H.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="studio-yebisu-597259"></a>
<a href="https://x.com/studio_yebisu/status/2131579293029597259"><img src="assets/previews/studio-yebisu-597259.gif" width="240" alt="用 C++ 渲染的 19 个镜头短片"></a>
<br><a href="https://video.twimg.com/amplify_video/2131579184141185025/vid/avc1/720x360/eE6gW9Su0-00UraI.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/studio_yebisu/status/2131579293029597259">用 C++ 渲染的 19 个镜头短片</a></b><br>
一支 60 秒、19 个镜头、约 3240 万个多边形的短片，全部用 C++ 写成，没有实拍素材，作者说用时约 1 小时 7 分钟。<br>
<sub>A 60-second film of 19 cuts and about 32.4M polygons, written in C++ with no live footage; the author says it took about 1 hour 7 minutes.</sub><br>
<a href="https://x.com/studio_yebisu">@studio_yebisu</a>
<br><a href="https://x.com/studio_yebisu/status/2131579293029597259">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131579184141185025/vid/avc1/720x360/eE6gW9Su0-00UraI.mp4">视频</a> · 2026-12-12
</td>
</tr>
</table>

[全部 564 条](works/3d-webgl.zh-CN.md)

<a id="animation-video"></a>

### 动画与视频

动画、影像和带声音的作品。 这里先列 9 条，共 920 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="elizaveta-ai-118479"></a>
<a href="https://x.com/Elizaveta_ai/status/2131841074440118479"><img src="assets/previews/elizaveta-ai-118479.gif" width="240" alt="一按暂停就消失的小狗"></a>
<br><a href="https://video.twimg.com/amplify_video/2131841008300101632/vid/avc1/784x720/96UIPPHUxxjMDpry.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/Elizaveta_ai/status/2131841074440118479">一按暂停就消失的小狗</a></b><br>
一段 14 秒的短片，复刻一个走红的视觉错觉：视频一暂停，画面里的狗就不见了。作者说是 GPT-6.3 Astra 做的。<br>
<sub>A 14-second take on a viral optical illusion: a dog that seems to vanish the moment you pause the video. The author credits GPT-6.3 Astra.</sub><br>
<a href="https://x.com/Elizaveta_ai">@Elizaveta_ai</a>
<br><a href="https://x.com/Elizaveta_ai/status/2131841074440118479">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131841008300101632/vid/avc1/784x720/96UIPPHUxxjMDpry.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="goal-breakdown-explainer-6-3"></a>
<a href="https://x.com/TheMoustafa_/status/2131471102853722370"><img src="assets/previews/goal-breakdown-explainer-6-3.gif" width="240" alt="一个进球，拆成带箭头和配音的解说片"></a>
<br><a href="https://video.twimg.com/amplify_video/2131468514510901248/vid/avc1/720x360/6vRWteXJkoBUMVjq.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/TheMoustafa_/status/2131471102853722370">一个进球，拆成带箭头和配音的解说片</a></b><br>
作者给模型一段进球视频，问防守哪里出了错。模型给每个球员打分，交回一支 90 秒的解说片，有箭头、球员高亮、配音和钢琴配乐。<br>
<sub>The author gave the model a clip of a goal and asked where the defence went wrong. It graded each player and returned a 90-second explainer with arrows, player highlights, a voice…</sub><br>
<a href="https://x.com/TheMoustafa_">@TheMoustafa_</a>
<br><a href="https://x.com/TheMoustafa_/status/2131471102853722370">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131468514510901248/vid/avc1/720x360/6vRWteXJkoBUMVjq.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="little-wing-guitar-lesson"></a>
<a href="https://x.com/gakonst/status/2131513729556815971"><img src="assets/previews/little-wing-guitar-lesson.gif" width="240" alt="一段现场演出，做成逐音标注的吉他课"></a>
<br><a href="https://video.twimg.com/amplify_video/2131513622597890048/vid/avc1/640x360/8vyZSSEcZHVEp471.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/gakonst/status/2131513729556815971">一段现场演出，做成逐音标注的吉他课</a></b><br>
作者让模型拿 Jimi Hendrix 1969 年现场演出的《Little Wing》做一节课：在画面上标注，同时配上同步的指板和六线谱。成品是一支 4 分半的教学视频。<br>
<sub>The author asked for a lesson on Jimi Hendrix's “Little Wing” from a 1969 live show, with annotations on the video synced to a fretboard and tab. The result is a 4.6-minute lesson.</sub><br>
<a href="https://x.com/gakonst">@gakonst</a>
<br><a href="https://x.com/gakonst/status/2131513729556815971">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131513622597890048/vid/avc1/640x360/8vyZSSEcZHVEp471.mp4">视频</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="most-ai-slop-video-6-3"></a>
<a href="https://x.com/MatthewBerman/status/2131483662709592168"><img src="assets/previews/most-ai-slop-video-6-3.gif" width="240" alt="「做一支 AI 味最重的视频」"></a>
<br><a href="https://video.twimg.com/amplify_video/2131483325835694080/vid/avc1/720x1280/nQJJF35-jk5i0Rf3.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/MatthewBerman/status/2131483662709592168">「做一支 AI 味最重的视频」</a></b><br>
一句提示词做出的 60 秒竖屏视频，作者说没有改动。用什么渲染的，作者没说。<br>
<sub>A 60-second vertical video from a one-line prompt, posted without changes. How it was rendered is not stated.</sub><br>
<a href="https://x.com/MatthewBerman">@MatthewBerman</a>
<br><a href="https://x.com/MatthewBerman/status/2131483662709592168">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131483325835694080/vid/avc1/720x1280/nQJJF35-jk5i0Rf3.mp4">视频</a> · 2026-12-11
<details><summary>提示词</summary><p>Make the most AI-slop video you possibly can</p></details>
</td>
<td width="33%" valign="top">
<a id="mnat-750305"></a>
<a href="https://x.com/_mnat_/status/2131543256177750305"><img src="assets/previews/mnat-750305.gif" width="240" alt="用采样重建 Daft Punk《One More Time》"></a>
<br><a href="https://video.twimg.com/amplify_video/2131542619528556545/vid/avc1/720x900/p52HK1D7ziTnwrJC.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/_mnat_/status/2131543256177750305">用采样重建 Daft Punk《One More Time》</a></b><br>
一段 78 秒的视频，用模型在网上找到的采样重建《One More Time》，作者认为这说明它能理解声音和画面。<br>
<sub>A 78-second video recreating One More Time from samples the model found online, which the author takes as proof of its audio and visual understanding.</sub><br>
<a href="https://x.com/_mnat_">@_mnat_</a>
<br><a href="https://x.com/_mnat_/status/2131543256177750305">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131542619528556545/vid/avc1/720x900/p52HK1D7ziTnwrJC.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="crystal-palace-blender-6-3"></a>
<a href="https://x.com/Dimillian/status/2131468152685121921"><img src="assets/previews/crystal-palace-blender-6-3.gif" width="240" alt="6.3 Astra 在 Blender 里复原水晶宫"></a>
<br><a href="https://video.twimg.com/amplify_video/2131286426536792064/vid/avc1/644x270/wviBWIp9O9u3rSGx.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/Dimillian/status/2131468152685121921">6.3 Astra 在 Blender 里复原水晶宫</a></b><br>
1936 年被大火烧毁的伦敦水晶宫，由模型在 Blender 里重新搭起来，做成一支 60 秒的 4K 片子。<br>
<sub>London's Crystal Palace, destroyed by fire in 1936, rebuilt by the model as a Blender scene and shown in a 60-second 4K film.</sub><br>
<a href="https://x.com/Dimillian">@Dimillian</a>
<br><a href="https://x.com/Dimillian/status/2131468152685121921">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131286426536792064/vid/avc1/644x270/wviBWIp9O9u3rSGx.mp4">视频</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="soranoumihime-942634"></a>
<a href="https://x.com/soranoumihime/status/2132034422165942634"><img src="assets/previews/soranoumihime-942634.gif" width="240" alt="从零复刻 Dialyn 的知名动画"></a>
<br><a href="https://video.twimg.com/amplify_video/2132033642696478720/vid/avc1/640x270/rirUX9ogs6Bn9v_Q.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/soranoumihime/status/2132034422165942634">从零复刻 Dialyn 的知名动画</a></b><br>
一段 9 秒的动画，复刻 Dialyn 一段有名的作品，作者说是模型从零做出来的。<br>
<sub>A 9-second remake of a famous animation by Dialyn, which the author says the model rebuilt from scratch.</sub><br>
<a href="https://x.com/soranoumihime">@soranoumihime</a>
<br><a href="https://x.com/soranoumihime/status/2132034422165942634">原帖</a> · <a href="https://video.twimg.com/amplify_video/2132033642696478720/vid/avc1/640x270/rirUX9ogs6Bn9v_Q.mp4">视频</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="mnat-258138"></a>
<a href="https://x.com/_mnat_/status/2131961432640258138"><img src="assets/previews/mnat-258138.gif" width="240" alt="在浏览器里模拟《Beat It》吉他独奏"></a>
<br><a href="https://video.twimg.com/amplify_video/2131960696363765760/vid/avc1/426x360/K7qV6R_ZFM3g6qYk.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/_mnat_/status/2131961432640258138">在浏览器里模拟《Beat It》吉他独奏</a></b><br>
在浏览器里实时物理模拟迈克尔·杰克逊《Beat It》的吉他独奏，按 Eddie 的指法弹出。作者说音色是 Astra 从录音室版本反推的。<br>
<sub>A real-time browser simulation of Eddie Van Halen's Beat It solo, played as his fingers played it; the author says Astra derived the tone from the studio take.</sub><br>
<a href="https://x.com/_mnat_">@_mnat_</a>
<br><a href="https://x.com/_mnat_/status/2131961432640258138">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131960696363765760/vid/avc1/426x360/K7qV6R_ZFM3g6qYk.mp4">视频</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="nostroah-603208"></a>
<a href="https://x.com/Nostroah/status/2131796004521603208"><img src="assets/previews/nostroah-603208.gif" width="240" alt="拆解一首心爱歌曲的分析视频"></a>
<br><a href="https://video.twimg.com/amplify_video/2131795437103329280/vid/avc1/720x900/Brwu9pKJXYCaeuJr.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/Nostroah/status/2131796004521603208">拆解一首心爱歌曲的分析视频</a></b><br>
一段约 2 分 16 秒的视频，拆解作者最喜欢的一首歌，作者说第一次就做成了，帖子没说是哪首歌。<br>
<sub>A video of about 2 minutes 16 seconds that breaks down one of the author's favorite songs; the author says it came out on the first try. The song isn't named.</sub><br>
<a href="https://x.com/Nostroah">@Nostroah</a>
<br><a href="https://x.com/Nostroah/status/2131796004521603208">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131795437103329280/vid/avc1/720x900/Brwu9pKJXYCaeuJr.mp4">视频</a> · 2026-12-12
</td>
</tr>
</table>

[全部 920 条](works/animation-video.zh-CN.md)

<a id="dataviz"></a>

### 数据可视化

数据可视化。 这里先列 9 条，共 12 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="ashebytes-335490"></a>
<a href="https://x.com/ashebytes/status/2131582293676335490"><img src="assets/previews/ashebytes-335490.gif" width="240" alt="由邮件收据和 Instagram 生成的数字衣橱"></a>
<br><a href="https://video.twimg.com/amplify_video/2131581846810959872/vid/avc1/640x360/1UwhMUDfnUPlRX7D.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/ashebytes/status/2131582293676335490">由邮件收据和 Instagram 生成的数字衣橱</a></b><br>
一段 40 秒的可视化，用 Gmail 收据和 Instagram 把作者的衣橱整理出来，作者说一次生成。<br>
<sub>A 40-second visualization of the author's wardrobe from Gmail receipts and Instagram, which the author says came from one shot.</sub><br>
<a href="https://x.com/ashebytes">@ashebytes</a>
<br><a href="https://x.com/ashebytes/status/2131582293676335490">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131581846810959872/vid/avc1/640x360/1UwhMUDfnUPlRX7D.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="danicrack18-752228"></a>
<a href="https://x.com/danicrack18_/status/2131887221187752228"><img src="assets/previews/danicrack18-752228.gif" width="240" alt="带战术地图的比赛追踪系统"></a>
<br><a href="https://video.twimg.com/amplify_video/2131883571929300992/vid/avc1/640x360/AanwM7nX9ebMPdRC.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/danicrack18_/status/2131887221187752228">带战术地图的比赛追踪系统</a></b><br>
一段 15 秒演示，作者在做的比赛追踪系统：追踪每名球员、同步战术地图、球轨迹，并可逐帧分析。<br>
<sub>A 15-second look at a system being built to track every play: players, a synced tactical map, ball trajectory and a frame-by-frame analysis view.</sub><br>
<a href="https://x.com/danicrack18_">@danicrack18_</a>
<br><a href="https://x.com/danicrack18_/status/2131887221187752228">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131883571929300992/vid/avc1/640x360/AanwM7nX9ebMPdRC.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="tualatrix-750054"></a>
<a href="https://x.com/tualatrix/status/2132657241379750054"><img src="assets/previews/tualatrix-750054.gif" width="240" alt="PopJSON 库的交互式讲解页"></a>
<br><a href="https://video.twimg.com/amplify_video/2132657160073228289/vid/avc1/720x1558/DEMF_Ip5AG7rSy4t.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/tualatrix/status/2132657241379750054">PopJSON 库的交互式讲解页</a></b><br>
GPT-6.3 Astra 做的交互式网页，讲解 Swift JSON 库 PopJSON 和 swift-yyjson 的区别。<br>
<sub>An interactive web page made by GPT-6.3 Astra that explains how the Swift JSON library PopJSON differs from swift-yyjson.</sub><br>
<a href="https://x.com/tualatrix">@tualatrix</a>
<br><a href="https://x.com/tualatrix/status/2132657241379750054">原帖</a> · <a href="https://tutu-studio.github.io/PopJSON">演示</a> · <a href="https://video.twimg.com/amplify_video/2132657160073228289/vid/avc1/720x1558/DEMF_Ip5AG7rSy4t.mp4">视频</a> · 2026-12-15
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="antcaveclub-367301"></a>
<a href="https://x.com/AntCaveClub/status/2131594432877367301"><img src="assets/previews/antcaveclub-367301.gif" width="240" alt="仅凭一张图推演的比特币三个月走势"></a>
<br><a href="https://video.twimg.com/amplify_video/2131590459629940736/vid/avc1/640x360/546KCInqI2shyj4x.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/AntCaveClub/status/2131594432877367301">仅凭一张图推演的比特币三个月走势</a></b><br>
只给了一张比特币图、没补充数据，模型推演了未来三个月的价格走势；视频 75 秒。<br>
<sub>Given only one BTC chart and no extra data, the model projected the price over the next three months; the clip is 75 seconds.</sub><br>
<a href="https://x.com/AntCaveClub">@AntCaveClub</a>
<br><a href="https://x.com/AntCaveClub/status/2131594432877367301">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131590459629940736/vid/avc1/640x360/546KCInqI2shyj4x.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="cactiium-804518"></a>
<a href="https://x.com/cactiium/status/2132492145839804518"><img src="assets/previews/cactiium-804518.gif" width="240" alt="zkTLS 交互式讲解"></a>
<br><a href="https://video.twimg.com/amplify_video/2132484498629505024/vid/avc1/638x360/7Xv88OabHCPsCrY6.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/cactiium/status/2132492145839804518">zkTLS 交互式讲解</a></b><br>
用 GPT-6.3 Astra 做的 zkTLS 原理交互式讲解，可以在 MPC 和 Proxy 模式间切换，并运行示例资金证明。<br>
<sub>An interactive explainer of how zkTLS works, built with GPT-6.3 Astra, where you can switch between MPC and Proxy modes and run a sample proof of funds.</sub><br>
<a href="https://x.com/cactiium">@cactiium</a>
<br><a href="https://x.com/cactiium/status/2132492145839804518">原帖</a> · <a href="https://video.twimg.com/amplify_video/2132484498629505024/vid/avc1/638x360/7Xv88OabHCPsCrY6.mp4">视频</a> · 2026-12-14
</td>
<td width="33%" valign="top">
<a id="sadalbert10-040660"></a>
<a href="https://x.com/SadAlbert10/status/2131489734124040660"><img src="assets/previews/sadalbert10-040660.gif" width="240" alt="Persistent 模式动画"></a>
<br><a href="https://video.twimg.com/amplify_video/2131489572886585345/vid/avc1/584x270/uS4nKiguehhkcqjT.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/SadAlbert10/status/2131489734124040660">Persistent 模式动画</a></b><br>
一段 14 秒的动画，作者称之为 persistent 模式动画，帖子没再说具体内容。<br>
<sub>A 14-second animation the author calls a persistent-mode animation; the post doesn't say more about what it shows.</sub><br>
<a href="https://x.com/SadAlbert10">@SadAlbert10</a>
<br><a href="https://x.com/SadAlbert10/status/2131489734124040660">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131489572886585345/vid/avc1/584x270/uS4nKiguehhkcqjT.mp4">视频</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="bil0090-126659"></a>
<a href="https://x.com/bil0090/status/2131852766486126659"><img src="assets/previews/bil0090-126659.gif" width="240" alt="各家实验室的 AI 进展时间线"></a>
<br><a href="https://video.twimg.com/amplify_video/2131852475908943872/vid/avc1/640x360/7hdPknKvMjb111Bp.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/bil0090/status/2131852766486126659">各家实验室的 AI 进展时间线</a></b><br>
一段近三分钟的时间线，对比年初与现在各家实验室、各个模型的 AI 水平。<br>
<sub>A nearly three-minute timeline comparing how AI looked at the start of the year with now, across labs and models.</sub><br>
<a href="https://x.com/bil0090">@bil0090</a>
<br><a href="https://x.com/bil0090/status/2131852766486126659">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131852475908943872/vid/avc1/640x360/7hdPknKvMjb111Bp.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="nodelay-743682"></a>
<a href="https://x.com/_nodelay/status/2131758916178743682"><img src="assets/previews/nodelay-743682.gif" width="240" alt="用 Astra Max 做的议题追踪可视化"></a>
<br><a href="https://video.twimg.com/amplify_video/2131758776730685440/vid/avc1/640x360/cF1gmIzhGGIPzMFM.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/_nodelay/status/2131758916178743682">用 Astra Max 做的议题追踪可视化</a></b><br>
一段 59 秒的议题追踪（issue tracker）可视化，作者说用 Astra Max 档做成。<br>
<sub>A 59-second visualization of an issue tracker, which the author says was built with Astra on the Max setting.</sub><br>
<a href="https://x.com/_nodelay">@_nodelay</a>
<br><a href="https://x.com/_nodelay/status/2131758916178743682">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131758776730685440/vid/avc1/640x360/cF1gmIzhGGIPzMFM.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="rvm0n-453979"></a>
<a href="https://x.com/rvm0n_/status/2131885467742453979"><img src="assets/previews/rvm0n-453979.gif" width="240" alt="乐谱可视化"></a>
<br><a href="https://video.twimg.com/amplify_video/2131883250029064194/vid/avc1/720x1280/TgmQPqaJNuJcox7e.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/rvm0n_/status/2131885467742453979">乐谱可视化</a></b><br>
一段 65 秒的乐谱可视化，用 GPT-6.3 Astra 制作，帖子没有其他说明。<br>
<sub>A 65-second sheet music visualization made with GPT-6.3 Astra; the post gives no other detail.</sub><br>
<a href="https://x.com/rvm0n_">@rvm0n_</a>
<br><a href="https://x.com/rvm0n_/status/2131885467742453979">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131883250029064194/vid/avc1/720x1280/TgmQPqaJNuJcox7e.mp4">视频</a> · 2026-12-12
</td>
</tr>
</table>

[全部 12 条](works/dataviz.zh-CN.md)

<a id="agents-automation"></a>

### 智能体与自动化

智能体和自动化流程。 这里先列 9 条，共 99 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="josegarciaor-322548"></a>
<a href="https://x.com/josegarciaor/status/2132056423597322548"><img src="assets/previews/josegarciaor-322548.gif" width="240" alt="用 ESP32 的 wifi 信号检测移动"></a>
<br><a href="https://video.twimg.com/amplify_video/2132055493120004096/vid/avc1/640x360/SOFPtee_wPqYIaaT.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/josegarciaor/status/2132056423597322548">用 ESP32 的 wifi 信号检测移动</a></b><br>
一段 16 秒测试，用家里几块 ESP32 通过 wifi 信号检测移动，没有摄像头或其他传感器。<br>
<sub>A 16-second test of whether several home ESP32 boards could detect movement from wifi waves, with no camera or other sensors.</sub><br>
<a href="https://x.com/josegarciaor">@josegarciaor</a>
<br><a href="https://x.com/josegarciaor/status/2132056423597322548">原帖</a> · <a href="https://video.twimg.com/amplify_video/2132055493120004096/vid/avc1/640x360/SOFPtee_wPqYIaaT.mp4">视频</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="damianonotes-505022"></a>
<a href="https://x.com/DamianoNotes/status/2131809442039505022"><img src="assets/previews/damianonotes-505022.gif" width="240" alt="自动制作长视频 YouTube 的流程"></a>
<br><a href="https://video.twimg.com/amplify_video/2131809288569921536/vid/avc1/640x360/Ehs-fJNQrq1xtZWb.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/DamianoNotes/status/2131809442039505022">自动制作长视频 YouTube 的流程</a></b><br>
一段 72 秒的视频，作者说从构思到制作全由模型完成、没有参考，并附上相关技能和提示词的流程，带演示链接。<br>
<sub>A 72-second video the author says was ideated and made entirely by the model with no references, plus a playbook of skills and prompts. Demo linked.</sub><br>
<a href="https://x.com/DamianoNotes">@DamianoNotes</a>
<br><a href="https://x.com/DamianoNotes/status/2131809442039505022">原帖</a> · <a href="https://damkit.pages.dev/">演示</a> · <a href="https://video.twimg.com/amplify_video/2131809288569921536/vid/avc1/640x360/Ehs-fJNQrq1xtZWb.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="adamdotnew-581998"></a>
<a href="https://x.com/adamdotnew/status/2131552297465581998"><img src="assets/previews/adamdotnew-581998.gif" width="240" alt="物理工程能力的说法与一段短片"></a>
<br><a href="https://video.twimg.com/amplify_video/2131550707866275840/vid/avc1/560x360/64IBxOR8EW7AuaAy.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/adamdotnew/status/2131552297465581998">物理工程能力的说法与一段短片</a></b><br>
一段 17 秒的视频，作者称 GPT-6.3 Astra 在物理工程上最强；帖子没说视频内容。<br>
<sub>A 17-second clip with the author's claim that GPT-6.3 Astra leads at physical engineering; the post doesn't say what the clip shows.</sub><br>
<a href="https://x.com/adamdotnew">@adamdotnew</a>
<br><a href="https://x.com/adamdotnew/status/2131552297465581998">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131550707866275840/vid/avc1/560x360/64IBxOR8EW7AuaAy.mp4">视频</a> · 2026-12-12
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="hansonw-654816"></a>
<a href="https://x.com/_hansonw/status/2131932917278654816"><img src="assets/previews/hansonw-654816.gif" width="240" alt="算出百叶窗该放下多少"></a>
<br><a href="https://video.twimg.com/amplify_video/2131931866307670016/vid/avc1/720x720/pVmuS5eHItKJjojT.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/_hansonw/status/2131932917278654816">算出百叶窗该放下多少</a></b><br>
一段 17 秒演示，给模型一个地址、房间的 LiDAR 扫描和七张照片，让它算出百叶窗该放下多少。<br>
<sub>A 17-second demo in which the model is given an address, a LiDAR scan of a room and seven photos to work out how far to lower the blinds.</sub><br>
<a href="https://x.com/_hansonw">@_hansonw</a>
<br><a href="https://x.com/_hansonw/status/2131932917278654816">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131931866307670016/vid/avc1/720x720/pVmuS5eHItKJjojT.mp4">视频</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="forwardeditor-427584"></a>
<a href="https://x.com/ForwardEditor/status/2131506886113427584"><img src="assets/previews/forwardeditor-427584.gif" width="240" alt="通过 MCP 在 DaVinci Resolve 里剪辑"></a>
<br><a href="https://video.twimg.com/amplify_video/2131506281412210688/vid/avc1/640x360/I9vP-t08tM1qCHAk.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/ForwardEditor/status/2131506886113427584">通过 MCP 在 DaVinci Resolve 里剪辑</a></b><br>
一段 44 秒演示，模型通过 MCP 在 DaVinci Resolve 中操作。<br>
<sub>A 44-second demo of the model working inside DaVinci Resolve through MCP.</sub><br>
<a href="https://x.com/ForwardEditor">@ForwardEditor</a>
<br><a href="https://x.com/ForwardEditor/status/2131506886113427584">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131506281412210688/vid/avc1/640x360/I9vP-t08tM1qCHAk.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="he-ta-033167"></a>
<a href="https://x.com/he__ta/status/2131735951580033167"><img src="assets/previews/he-ta-033167.gif" width="240" alt="三行提示在 Persistent 模式下的成果"></a>
<br><a href="https://video.twimg.com/amplify_video/2131735570334502912/vid/avc1/640x360/Meu2_5flD2qQxefs.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/he__ta/status/2131735951580033167">三行提示在 Persistent 模式下的成果</a></b><br>
一段 57 秒的成果；作者说是 Persistent 模式一次生成，提示只有三行，帖子没说具体内容。<br>
<sub>A 57-second result; the author says Persistent mode, one shot, and a prompt of only three lines. The post doesn't say what it is.</sub><br>
<a href="https://x.com/he__ta">@he__ta</a>
<br><a href="https://x.com/he__ta/status/2131735951580033167">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131735570334502912/vid/avc1/640x360/Meu2_5flD2qQxefs.mp4">视频</a> · 2026-12-12
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="eback-4u-365748"></a>
<a href="https://x.com/eback_4u/status/2131640071124365748"><img src="assets/previews/eback-4u-365748.gif" width="240" alt="通过 MCP 操作 DaVinci Resolve"></a>
<br><a href="https://video.twimg.com/amplify_video/2131639715715760128/vid/avc1/640x360/zHYDpxVv5q4L3O7C.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/eback_4u/status/2131640071124365748">通过 MCP 操作 DaVinci Resolve</a></b><br>
一段 30 秒演示，模型通过 MCP 自己操作 DaVinci Resolve。<br>
<sub>A 30-second demo in which the model operates DaVinci Resolve itself through MCP.</sub><br>
<a href="https://x.com/eback_4u">@eback_4u</a>
<br><a href="https://x.com/eback_4u/status/2131640071124365748">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131639715715760128/vid/avc1/640x360/zHYDpxVv5q4L3O7C.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="finnardley-560600"></a>
<a href="https://x.com/finnardley/status/2131856696058560600"><img src="assets/previews/finnardley-560600.gif" width="240" alt="一句话复刻的 3D 地图频道"></a>
<br><a href="https://video.twimg.com/amplify_video/2131854536306200576/vid/avc1/720x1280/_SvIxL-lJX0eEow3.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/finnardley/status/2131856696058560600">一句话复刻的 3D 地图频道</a></b><br>
一段 61 秒视频，复刻某个大型 3D 地图频道；作者说一句提示、视频生成花费 0 美元，并附免费工作流和技能，带演示链接。<br>
<sub>A 61-second recreation of a large 3D map video channel; the author says one prompt and $0 on video generation, with a free workflow and skill. Demo linked.</sub><br>
<a href="https://x.com/finnardley">@finnardley</a>
<br><a href="https://x.com/finnardley/status/2131856696058560600">原帖</a> · <a href="https://finnardley.com/kitss">演示</a> · <a href="https://video.twimg.com/amplify_video/2131854536306200576/vid/avc1/720x1280/_SvIxL-lJX0eEow3.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="dken-w-819306"></a>
<a href="https://x.com/dken_w/status/2131810298994819306"><img src="assets/previews/dken-w-819306.gif" width="240" alt="Persistent 模式跑三小时的成果"></a>
<br><a href="https://video.twimg.com/amplify_video/2131810188583944192/vid/avc1/640x360/voCbRNZLcqLr1rdJ.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/dken_w/status/2131810298994819306">Persistent 模式跑三小时的成果</a></b><br>
一段 34 秒的 Persistent 模式成果；作者说用类似另一帖的提示词跑了约 3 小时，一次生成。<br>
<sub>A 34-second result from Persistent mode; the author says it ran about 3 hours from a prompt like another post's, in one shot.</sub><br>
<a href="https://x.com/dken_w">@dken_w</a>
<br><a href="https://x.com/dken_w/status/2131810298994819306">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131810188583944192/vid/avc1/640x360/voCbRNZLcqLr1rdJ.mp4">视频</a> · 2026-12-12
</td>
</tr>
</table>

[全部 99 条](works/agents-automation.zh-CN.md)

<a id="creative-coding"></a>

### 创意编程

创意编程，以及没有更窄分类的代码作品。 这里先列 9 条，共 454 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="aimikoda-546625"></a>
<a href="https://x.com/aimikoda/status/2131560823101546625"><img src="assets/previews/aimikoda-546625.gif" width="240" alt="拿模型当测谎仪的一次尝试"></a>
<br><a href="https://video.twimg.com/amplify_video/2131560308162383873/vid/avc1/640x360/rK52Q_Gbrovfp9uu.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/aimikoda/status/2131560823101546625">拿模型当测谎仪的一次尝试</a></b><br>
一段 82 秒的视频，作者尝试让 GPT-6.3 Astra 充当测谎仪，帖子没说具体做法和结果。<br>
<sub>An 82-second video of the author trying the model as a lie detector; the post gives no details of the method or the result.</sub><br>
<a href="https://x.com/aimikoda">@aimikoda</a>
<br><a href="https://x.com/aimikoda/status/2131560823101546625">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131560308162383873/vid/avc1/640x360/rK52Q_Gbrovfp9uu.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="theo-818179"></a>
<a href="https://x.com/theo/status/2131469258349818179"><img src="assets/previews/theo-818179.gif" width="240" alt="Theo 谈 GPT-6.3 Astra 的长视频"></a>
<br><a href="https://video.twimg.com/amplify_video/2131468711362252800/vid/avc1/640x360/GrU_Rpp9zkGOTN1D.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/theo/status/2131469258349818179">Theo 谈 GPT-6.3 Astra 的长视频</a></b><br>
Theo 发布的约 23 分钟视频，帖子称它是有史以来最好的模型，内容是对模型的评价，不是单个作品。<br>
<sub>A roughly 23-minute video from Theo, whose post calls it the best model ever made; it is commentary on the model rather than a single work.</sub><br>
<a href="https://x.com/theo">@theo</a>
<br><a href="https://x.com/theo/status/2131469258349818179">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131468711362252800/vid/avc1/640x360/GrU_Rpp9zkGOTN1D.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="arm-assembly-64k-demo"></a>
<a href="https://x.com/0x00B1/status/2131492760255369600"><img src="assets/previews/arm-assembly-64k-demo.gif" width="240" alt="ARM 汇编写的 64KiB demo"></a>
<br><a href="https://video.twimg.com/amplify_video/2131492364266934272/vid/avc1/640x360/Tm5AGHUnu-PAWCdg.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/0x00B1/status/2131492760255369600">ARM 汇编写的 64KiB demo</a></b><br>
一段塞进 64KiB 的 demoscene 风格视听作品，全部用 ARM 汇编写成，跑在 M5 上。作者说模型一次就写成了。<br>
<sub>A demoscene-style audiovisual piece that fits in 64 KiB, written entirely in ARM assembly to run on an M5. The author says the model wrote it in one go.</sub><br>
<a href="https://x.com/0x00B1">@0x00B1</a>
<br><a href="https://x.com/0x00B1/status/2131492760255369600">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131492364266934272/vid/avc1/640x360/Tm5AGHUnu-PAWCdg.mp4">视频</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="sci-fi-worlds-thread-6-3"></a>
<a href="https://x.com/davis7/status/2131482130106773628"><img src="assets/previews/sci-fi-worlds-thread-6-3.gif" width="240" alt="科幻世界、飞船和地牢游戏，素材全部从零做"></a>
<br><a href="https://video.twimg.com/amplify_video/2131474850430803968/vid/avc1/640x360/0zguKuwwyU9ygNF8.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/davis7/status/2131482130106773628">科幻世界、飞船和地牢游戏，素材全部从零做</a></b><br>
一串 7 条的帖子。开头是一支 172 秒的 4K 科幻概念片，后面有飞船穿过机库的镜头、支持三人联机的第一人称地牢，等等。<br>
<sub>A 7-post thread. It opens with a 172-second 4K sci-fi concept film, then shows a stealth ship flying through a hangar, a first-person dungeon with three-player support, and more.</sub><br>
<a href="https://x.com/davis7">@davis7</a>
<br><a href="https://x.com/davis7/status/2131482130106773628">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131474850430803968/vid/avc1/640x360/0zguKuwwyU9ygNF8.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="ydmdv-922905"></a>
<a href="https://x.com/ydmdv/status/2131747260471922905"><img src="assets/previews/ydmdv-922905.gif" width="240" alt="庆祝 GPT-6.3 发布的短片"></a>
<br><a href="https://video.twimg.com/amplify_video/2131746980464357377/vid/avc1/640x360/QG6mMCpdDxtKPv7n.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/ydmdv/status/2131747260471922905">庆祝 GPT-6.3 发布的短片</a></b><br>
作者某天早上用 Codex 做的 27 秒视频，用来庆祝 GPT-6.3 发布，帖子没说内容。<br>
<sub>A 27-second video the author made in Codex one morning to mark GPT-6.3's launch; the post doesn't say what it shows.</sub><br>
<a href="https://x.com/ydmdv">@ydmdv</a>
<br><a href="https://x.com/ydmdv/status/2131747260471922905">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131746980464357377/vid/avc1/640x360/QG6mMCpdDxtKPv7n.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="soyukke-game-368373"></a>
<a href="https://x.com/soyukke_game/status/2131515043137368373"><img src="assets/previews/soyukke-game-368373.gif" width="240" alt="作者看不懂其厉害之处的 36 秒视频"></a>
<br><a href="https://video.twimg.com/amplify_video/2131514962858409984/vid/avc1/640x270/TlmmC05vysZp3ASq.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/soyukke_game/status/2131515043137368373">作者看不懂其厉害之处的 36 秒视频</a></b><br>
一段 36 秒视频；日语帖子只是笑着感叹，没说内容。<br>
<sub>A 36-second video; the Japanese post is only a laughing reaction and doesn't say what it shows.</sub><br>
<a href="https://x.com/soyukke_game">@soyukke_game</a>
<br><a href="https://x.com/soyukke_game/status/2131515043137368373">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131514962858409984/vid/avc1/640x270/TlmmC05vysZp3ASq.mp4">视频</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="petergostev-322476"></a>
<a href="https://x.com/petergostev/status/2131487507871322476"><img src="assets/previews/petergostev-322476.gif" width="240" alt="纯 C++ 写出的 Craig Federighi"></a>
<br><a href="https://video.twimg.com/amplify_video/2131487348881809411/vid/avc1/720x900/q5vLad04ii2TcaMS.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/petergostev/status/2131487507871322476">纯 C++ 写出的 Craig Federighi</a></b><br>
一段 18 秒的片段，Craig Federighi 的形象完全用 C++ 代码做成，是作者第二次尝试这个题材。<br>
<sub>An 18-second clip of Craig Federighi made 100% in C++ code; the author's second attempt at the same subject.</sub><br>
<a href="https://x.com/petergostev">@petergostev</a>
<br><a href="https://x.com/petergostev/status/2131487507871322476">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131487348881809411/vid/avc1/720x900/q5vLad04ii2TcaMS.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="teka088-137442"></a>
<a href="https://x.com/teKa088/status/2131741919051137442"><img src="assets/previews/teka088-137442.gif" width="240" alt="一笔笔画出的超级赛亚人 3 悟空"></a>
<br><a href="https://video.twimg.com/amplify_video/2131740989156929536/vid/avc1/640x360/p3bJ3e5kUvvDJGKv.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/teKa088/status/2131741919051137442">一笔笔画出的超级赛亚人 3 悟空</a></b><br>
一段约 1 分钟的视频，完整展示超级赛亚人 3 形态悟空的绘制过程。作者说提示词很简单，5 分钟就完成了。<br>
<sub>A 1-minute video showing the whole process of drawing Goku in his Super Saiyan 3 form; the author says a simple prompt produced it in 5 minutes.</sub><br>
<a href="https://x.com/teKa088">@teKa088</a>
<br><a href="https://x.com/teKa088/status/2131741919051137442">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131740989156929536/vid/avc1/640x360/p3bJ3e5kUvvDJGKv.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="damianonotes-305428"></a>
<a href="https://x.com/DamianoNotes/status/2132060145362305428"><img src="assets/previews/damianonotes-305428.gif" width="240" alt="用免费起始文件 3 分钟做出的东西"></a>
<br><a href="https://video.twimg.com/amplify_video/2132059550404554752/vid/avc1/640x360/Jze77UdoDorSmr32.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/DamianoNotes/status/2132060145362305428">用免费起始文件 3 分钟做出的东西</a></b><br>
一段 10 秒演示；作者说一句提示、3 分钟，没有外部素材，起点是 damkit.pages.dev 的免费文件，带演示链接。<br>
<sub>A 10-second demo; the author says one prompt, 3 minutes, no outside assets, starting from a free file on damkit.pages.dev. Demo linked.</sub><br>
<a href="https://x.com/DamianoNotes">@DamianoNotes</a>
<br><a href="https://x.com/DamianoNotes/status/2132060145362305428">原帖</a> · <a href="https://damkit.pages.dev/">演示</a> · <a href="https://video.twimg.com/amplify_video/2132059550404554752/vid/avc1/640x360/Jze77UdoDorSmr32.mp4">视频</a> · 2026-12-13
</td>
</tr>
</table>

[全部 454 条](works/creative-coding.zh-CN.md)

<a id="use-cases"></a>

## 使用场景

用这个模型讲清楚一件事：讲解、模拟、课程。 这里先列 9 条，共 45 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="elietoubiana-594789"></a>
<a href="https://x.com/elietoubiana/status/2131530157823594789"><img src="assets/previews/elietoubiana-594789.gif" width="240" alt="在高难度放射影像上的测试"></a>
<br><a href="https://video.twimg.com/amplify_video/2131530101099773952/vid/avc1/640x360/yBqosYu8yjF-JhRg.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/elietoubiana/status/2131530157823594789">在高难度放射影像上的测试</a></b><br>
一段 12 秒片段，作者拿最难的一组放射影像测试模型，帖子没给出结果。<br>
<sub>A 12-second clip of the model being tested on the author's hardest radiology images; the post doesn't give results.</sub><br>
<a href="https://x.com/elietoubiana">@elietoubiana</a>
<br><a href="https://x.com/elietoubiana/status/2131530157823594789">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131530101099773952/vid/avc1/640x360/yBqosYu8yjF-JhRg.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="deryatr-504682"></a>
<a href="https://x.com/DeryaTR_/status/2131507984966504682"><img src="assets/previews/deryatr-504682.gif" width="240" alt="免疫细胞信号传导模拟器"></a>
<br><a href="https://video.twimg.com/amplify_video/2131507766837530624/vid/avc1/640x360/z7fJrCqNHbKPulGa.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/DeryaTR_/status/2131507984966504682">免疫细胞信号传导模拟器</a></b><br>
一段 2 分钟的免疫细胞信号传导模拟器演示；作者认为这是迄今最复杂的同类模拟器。<br>
<sub>A 2-minute demo of an immune cell signaling simulator; the author believes it is the most complex one ever built.</sub><br>
<a href="https://x.com/DeryaTR_">@DeryaTR_</a>
<br><a href="https://x.com/DeryaTR_/status/2131507984966504682">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131507766837530624/vid/avc1/640x360/z7fJrCqNHbKPulGa.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="0interestrates-908325"></a>
<a href="https://x.com/0interestrates/status/2131570192144908325"><img src="assets/previews/0interestrates-908325.gif" width="240" alt="Blender 里的台积电晶圆厂内景"></a>
<br><a href="https://video.twimg.com/amplify_video/2131564212166262784/vid/avc1/640x360/_bEqfmlUowBJoRJQ.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/0interestrates/status/2131570192144908325">Blender 里的台积电晶圆厂内景</a></b><br>
一段两分半钟的 Blender 漫游，带你进入台积电晶圆厂，作者想借此了解芯片怎么造。<br>
<sub>A 2.5-minute Blender tour inside a TSMC fab, which the author asked for to learn how chips are made.</sub><br>
<a href="https://x.com/0interestrates">@0interestrates</a>
<br><a href="https://x.com/0interestrates/status/2131570192144908325">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131564212166262784/vid/avc1/640x360/_bEqfmlUowBJoRJQ.mp4">视频</a> · 2026-12-12
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="rileybrown-249128"></a>
<a href="https://x.com/rileybrown/status/2132117315500249128"><img src="assets/previews/rileybrown-249128.gif" width="240" alt="测试视觉理解并讲解全过程"></a>
<br><a href="https://video.twimg.com/amplify_video/2132117232553537536/vid/avc1/640x360/KPhfEMmwjyUUk3Aw.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/rileybrown/status/2132117315500249128">测试视觉理解并讲解全过程</a></b><br>
一段 6 分钟视频，作者测试模型的视觉理解，再让它解释自己是怎么做到的。<br>
<sub>A 6-minute video in which the author tests the model's visual understanding and then has it explain how it did everything.</sub><br>
<a href="https://x.com/rileybrown">@rileybrown</a>
<br><a href="https://x.com/rileybrown/status/2132117315500249128">原帖</a> · <a href="https://video.twimg.com/amplify_video/2132117232553537536/vid/avc1/640x360/KPhfEMmwjyUUk3Aw.mp4">视频</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="khajochi-669166"></a>
<a href="https://x.com/khajochi/status/2131963981061669166"><img src="assets/previews/khajochi-669166.gif" width="240" alt="拆解舞蹈走位并生成练习可视化"></a>
<br><a href="https://video.twimg.com/amplify_video/2131962438090407936/vid/avc1/720x720/25YEcBShTBRCEEiT.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/khajochi/status/2131963981061669166">拆解舞蹈走位并生成练习可视化</a></b><br>
一段 44 秒的视频，模型拆解一段舞蹈的走位，并生成可跟着练习的可视化画面。<br>
<sub>A 44-second video in which the model breaks a dance routine into positions and makes visuals to practise along with, per the Thai post.</sub><br>
<a href="https://x.com/khajochi">@khajochi</a>
<br><a href="https://x.com/khajochi/status/2131963981061669166">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131962438090407936/vid/avc1/720x720/25YEcBShTBRCEEiT.mp4">视频</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="zubububu-385295"></a>
<a href="https://x.com/zubububu/status/2132004146098385295"><img src="assets/previews/zubububu-385295.gif" width="240" alt="对比视频中的谱面与实际演奏"></a>
<br><a href="https://video.twimg.com/amplify_video/2132004019027759104/vid/avc1/720x1122/139f_3UXpe7TcyZB.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/zubububu/status/2132004146098385295">对比视频中的谱面与实际演奏</a></b><br>
一段 18 秒的页面，模型根据要求把视频里的谱面和实际操作做对比，并显示差异。<br>
<sub>An 18-second page the model produced from the request to compare a video's score with the player's actual moves and show the differences.</sub><br>
<a href="https://x.com/zubububu">@zubububu</a>
<br><a href="https://x.com/zubububu/status/2132004146098385295">原帖</a> · <a href="https://video.twimg.com/amplify_video/2132004019027759104/vid/avc1/720x1122/139f_3UXpe7TcyZB.mp4">视频</a> · 2026-12-13
<details><summary>提示词</summary><p>この動画の譜面と、実際に行っている操作を比較して違いを見れるようにして</p></details>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="vincenzolandino-018509"></a>
<a href="https://x.com/vincenzolandino/status/2131914711684018509"><img src="assets/previews/vincenzolandino-018509.gif" width="240" alt="2021 阿布扎比最后两圈拆解"></a>
<br><a href="https://video.twimg.com/amplify_video/2131914625197256704/vid/avc1/640x360/oy5TJNtPmDOGGhjL.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/vincenzolandino/status/2131914711684018509">2021 阿布扎比最后两圈拆解</a></b><br>
一段 139 秒视频，模型拆解 2021 年阿布扎比大奖赛的最后两圈，帖子没有更多说明。<br>
<sub>A 139-second video in which the model breaks down the final two laps of the 2021 Abu Dhabi race; the post says little more.</sub><br>
<a href="https://x.com/vincenzolandino">@vincenzolandino</a>
<br><a href="https://x.com/vincenzolandino/status/2131914711684018509">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131914625197256704/vid/avc1/640x360/oy5TJNtPmDOGGhjL.mp4">视频</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="ali-nojoumi-189081"></a>
<a href="https://x.com/ali_nojoumi/status/2131749091768189081"><img src="assets/previews/ali-nojoumi-189081.gif" width="240" alt="讲解充电电钻原理的 HTML 页面"></a>
<br><a href="https://video.twimg.com/amplify_video/2131745669085827072/vid/avc1/566x270/jy5aQeKKxg9S7R9v.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/ali_nojoumi/status/2131749091768189081">讲解充电电钻原理的 HTML 页面</a></b><br>
一段 64 秒的演示，模型应要求生成一个 HTML 文件，概括讲解充电电钻的工作原理。<br>
<sub>A 64-second look at a single HTML file the model made when asked for a general explanation of how a cordless drill works.</sub><br>
<a href="https://x.com/ali_nojoumi">@ali_nojoumi</a>
<br><a href="https://x.com/ali_nojoumi/status/2131749091768189081">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131745669085827072/vid/avc1/566x270/jy5aQeKKxg9S7R9v.mp4">视频</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="ironstevezhou-212689"></a>
<a href="https://x.com/IronSteveZhou/status/2131879416968212689"><img src="assets/previews/ironstevezhou-212689.gif" width="240" alt="用 Python 重建 Radiohead 开头 30 秒"></a>
<br><a href="https://video.twimg.com/amplify_video/2131878627176529920/vid/avc1/640x360/zho2-udxEg0VM48Z.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/IronSteveZhou/status/2131879416968212689">用 Python 重建 Radiohead 开头 30 秒</a></b><br>
一段 2 分钟视频，讲解如何用 Python 重建《Everything in Its Right Place》的前 30 秒；作者说不到 10 分钟，没用 Suno MCP。<br>
<sub>A 2-minute video explaining how the first 30 seconds of Everything in Its Right Place were rebuilt in Python; the author says under 10 minutes, no Suno MCP.</sub><br>
<a href="https://x.com/IronSteveZhou">@IronSteveZhou</a>
<br><a href="https://x.com/IronSteveZhou/status/2131879416968212689">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131878627176529920/vid/avc1/640x360/zho2-udxEg0VM48Z.mp4">视频</a> · 2026-12-12
<details><summary>提示词</summary><p>Reconstruct the first 30s from Radiohead 'Everything is in its right place' and make a 2-min video explaining in detail what you did.</p></details>
</td>
</tr>
</table>

[全部 45 条](works/use-cases.zh-CN.md)

<a id="prompts"></a>

## 提示词

带有公开提示词的条目。它们同时出现在各自的主题分类里。 这里先列 9 条，共 226 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="most-ai-slop-video-6-3"></a>
<a href="https://x.com/MatthewBerman/status/2131483662709592168"><img src="assets/previews/most-ai-slop-video-6-3.gif" width="240" alt="「做一支 AI 味最重的视频」"></a>
<br><a href="https://video.twimg.com/amplify_video/2131483325835694080/vid/avc1/720x1280/nQJJF35-jk5i0Rf3.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/MatthewBerman/status/2131483662709592168">「做一支 AI 味最重的视频」</a></b><br>
一句提示词做出的 60 秒竖屏视频，作者说没有改动。用什么渲染的，作者没说。<br>
<sub>A 60-second vertical video from a one-line prompt, posted without changes. How it was rendered is not stated.</sub><br>
<a href="https://x.com/MatthewBerman">@MatthewBerman</a>
<br><a href="https://x.com/MatthewBerman/status/2131483662709592168">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131483325835694080/vid/avc1/720x1280/nQJJF35-jk5i0Rf3.mp4">视频</a> · 2026-12-11
<details><summary>提示词</summary><p>Make the most AI-slop video you possibly can</p></details>
</td>
<td width="33%" valign="top">
<a id="tackn79-172714"></a>
<a href="https://x.com/TacKn79/status/2131744659064172714"><img src="assets/previews/tackn79-172714.gif" width="240" alt="看演奏视频写出 TAB 谱"></a>
<br><a href="https://video.twimg.com/amplify_video/2131744611022630912/vid/avc1/640x360/_zAYY930UA3atu9t.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/TacKn79/status/2131744659064172714">看演奏视频写出 TAB 谱</a></b><br>
作者把另一条帖子里的视频发给模型，只说了句“做个 TAB 谱”，84 秒视频展示它写出的谱子，用的是 ChatGPT Plus。<br>
<sub>The author sent the model a video from another post with just a request to write tablature; this 84-second clip shows the TAB it produced, on ChatGPT Plus.</sub><br>
<a href="https://x.com/TacKn79">@TacKn79</a>
<br><a href="https://x.com/TacKn79/status/2131744659064172714">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131744611022630912/vid/avc1/640x360/_zAYY930UA3atu9t.mp4">视频</a> · 2026-12-12
<details><summary>提示词</summary><p>TAB譜作ってみて</p></details>
</td>
<td width="33%" valign="top">
<a id="akakuma0219-945746"></a>
<a href="https://x.com/akakuma0219/status/2131561938668945746"><img src="assets/previews/akakuma0219-945746.gif" width="240" alt="Three.js 海盗船炮战游戏"></a>
<br><a href="https://video.twimg.com/amplify_video/2131561086994497536/vid/avc1/640x360/xvtwyqoAl0dOnjGy.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/akakuma0219/status/2131561938668945746">Three.js 海盗船炮战游戏</a></b><br>
一款海盗船互相开炮的 Three.js 游戏，来自一句话需求。作者说 20 分钟做成，只用代码，没用 Blender。<br>
<sub>A Three.js game in which pirate ships trade cannon fire, built from a one-line request; the author says it took 20 minutes, code only, no Blender.</sub><br>
<a href="https://x.com/akakuma0219">@akakuma0219</a>
<br><a href="https://x.com/akakuma0219/status/2131561938668945746">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131561086994497536/vid/avc1/640x360/xvtwyqoAl0dOnjGy.mp4">视频</a> · 2026-12-12
<details><summary>提示词</summary><p>海賊船で大砲で撃ち合うゲーム作って</p></details>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="lanzhiai-506400"></a>
<a href="https://x.com/LanzhiAI/status/2131782281404506400"><img src="assets/previews/lanzhiai-506400.gif" width="240" alt="周杰伦《稻香》完整 MV"></a>
<br><a href="https://video.twimg.com/amplify_video/2131781736946077696/vid/avc1/640x360/iGibU7HIoRz7Ju-v.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/LanzhiAI/status/2131782281404506400">周杰伦《稻香》完整 MV</a></b><br>
一句话生成的周杰伦《稻香》完整 MV，3 分 43 秒、1080p。作者说用时 13 分 31 秒，自己下载音频，按节拍剪成 61 个镜头。<br>
<sub>A 3:43, 1080p music video for Jay Chou's Dao Xiang from one line; the author says it took 13.5 minutes, fetched the song itself and cut 61 shots to the beat.</sub><br>
<a href="https://x.com/LanzhiAI">@LanzhiAI</a>
<br><a href="https://x.com/LanzhiAI/status/2131782281404506400">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131781736946077696/vid/avc1/640x360/iGibU7HIoRz7Ju-v.mp4">视频</a> · 2026-12-12
<details><summary>提示词</summary><p>给我生成一个周杰伦稻香的 MV</p></details>
</td>
<td width="33%" valign="top">
<a id="norio-016086"></a>
<a href="https://x.com/norio/status/2132064425373016086"><img src="assets/previews/norio-016086.gif" width="240" alt="33 分钟做成的全局光照 Three.js 场景"></a>
<br><a href="https://video.twimg.com/amplify_video/2132063135528067072/vid/avc1/640x360/joUIwTCs0r__upmE.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/norio/status/2132064425373016086">33 分钟做成的全局光照 Three.js 场景</a></b><br>
带 HDR 全局光照的 Three.js 场景；作者说用 Max 档、33 分钟完成，飞机和乌鸦是后加的，并附上提示词。<br>
<sub>A Three.js scene with HDR global illumination; the author says Max effort, 33 minutes, and added the plane and crows afterward. Prompt shared.</sub><br>
<a href="https://x.com/norio">@norio</a>
<br><a href="https://x.com/norio/status/2132064425373016086">原帖</a> · <a href="https://video.twimg.com/amplify_video/2132063135528067072/vid/avc1/640x360/joUIwTCs0r__upmE.mp4">视频</a> · 2026-12-13
<details><summary>提示词</summary><p>Three.js を使用し、HDR対応のグローバルイルミネーション（間接光・バウンスライト）を用いて</p></details>
</td>
<td width="33%" valign="top">
<a id="odinlovis-125216"></a>
<a href="https://x.com/OdinLovis/status/2131825651758125216"><img src="assets/previews/odinlovis-125216.gif" width="240" alt="Cloud Lab：可切开穿行的 WebGL 云"></a>
<br><a href="https://video.twimg.com/amplify_video/2131825545273057280/vid/avc1/640x360/UeMf0iTaE0DyQdmu.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/OdinLovis/status/2131825651758125216">Cloud Lab：可切开穿行的 WebGL 云</a></b><br>
基于云层散射光线研究做成的 WebGL 库，可以实时切开云、移动太阳并穿过缺口，附代码和演示。<br>
<sub>A WebGL library based on research into cloud light scattering: cut a cloud open, shift the sun, and fly through the opening in real time. Code and demo linked.</sub><br>
<a href="https://x.com/OdinLovis">@OdinLovis</a>
<br><a href="https://x.com/OdinLovis/status/2131825651758125216">原帖</a> · <a href="https://github.com/lovisdotio/cloud-lab">演示</a> · <a href="https://video.twimg.com/amplify_video/2131825545273057280/vid/avc1/640x360/UeMf0iTaE0DyQdmu.mp4">视频</a> · 2026-12-12
<details><summary>提示词</summary><p>turn research papers on how clouds scatter light into a WebGL library you can fly through.</p></details>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="baran-robin-603878"></a>
<a href="https://x.com/baran__robin/status/2131546810984603878"><img src="assets/previews/baran-robin-603878.gif" width="240" alt="26 分钟做成的 Higgsfield 发布片"></a>
<br><a href="https://video.twimg.com/amplify_video/2131544282443988992/vid/avc1/640x360/_MUOWTlEcDDIOISk.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/baran__robin/status/2131546810984603878">26 分钟做成的 Higgsfield 发布片</a></b><br>
一支 30 秒的 Higgsfield 发布视频，来自一句提示词；作者说用了 26 分钟。<br>
<sub>A 30-second launch video for Higgsfield from a one-line prompt; the author says it took 26 minutes.</sub><br>
<a href="https://x.com/baran__robin">@baran__robin</a>
<br><a href="https://x.com/baran__robin/status/2131546810984603878">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131544282443988992/vid/avc1/640x360/_MUOWTlEcDDIOISk.mp4">视频</a> · 2026-12-12
<details><summary>提示词</summary><p>Create a launch video for @higgsfield_ai. Make no mistakes.</p></details>
</td>
<td width="33%" valign="top">
<a id="melothemyth777-650608"></a>
<a href="https://x.com/Melothemyth777/status/2131670599596650608"><img src="assets/previews/melothemyth777-650608.gif" width="240" alt="法拉利 458 Italia V8 发动机装配视频"></a>
<br><a href="https://video.twimg.com/amplify_video/2131670207110217728/vid/avc1/640x360/vBHfIxMGKUZJ6ly3.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/Melothemyth777/status/2131670599596650608">法拉利 458 Italia V8 发动机装配视频</a></b><br>
一段 90 秒视频，从组装 458 Italia 的 V8 发动机开始；作者说一句提示、ultra 档跑了 2 小时 11 分钟。<br>
<sub>A 90-second video starting with building the 458 Italia's V8; the author says one prompt and 2 hours 11 minutes on the ultra setting.</sub><br>
<a href="https://x.com/Melothemyth777">@Melothemyth777</a>
<br><a href="https://x.com/Melothemyth777/status/2131670599596650608">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131670207110217728/vid/avc1/640x360/vBHfIxMGKUZJ6ly3.mp4">视频</a> · 2026-12-12
<details><summary>提示词</summary><p>Ferrari 458 Italia’nın V8 motorunu inşa ederek başla.</p></details>
</td>
<td width="33%" valign="top">
<a id="rezait00-663501"></a>
<a href="https://x.com/RezAIT00/status/2131490871396663501"><img src="assets/previews/rezait00-663501.gif" width="240" alt="18 分钟做出的 FPS 与预告片"></a>
<br><a href="https://video.twimg.com/amplify_video/2131490352137646080/vid/avc1/640x360/UbWg26JLz5Ziq750.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/RezAIT00/status/2131490871396663501">18 分钟做出的 FPS 与预告片</a></b><br>
一段 26 秒视频，展示一款第一人称射击游戏和它的预告片，提示词要求超写实 FPS；作者说用了 18 分钟。<br>
<sub>A 26-second video of a first-person shooter plus a trailer, from a prompt asking for an ultra-realistic FPS; the author says it took 18 minutes.</sub><br>
<a href="https://x.com/RezAIT00">@RezAIT00</a>
<br><a href="https://x.com/RezAIT00/status/2131490871396663501">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131490352137646080/vid/avc1/640x360/UbWg26JLz5Ziq750.mp4">视频</a> · 2026-12-11
<details><summary>提示词</summary><p>MAKE AN FPS, EVERYTHING ULTRA REALISTIC then make a beautiful trailer mp4</p></details>
</td>
</tr>
</table>

[全部 226 条](works/prompts.zh-CN.md)

<a id="tutorials"></a>

## 教程与指南

教程、迁移说明和做法笔记。 这里先列 7 条，共 7 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="cpp-3d-styles"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://github.com/petergpt/cpp-3d-styles">C++ 3D 风格库：630 种代码视频画风</a></b><br>
630 种动画风格，每种都有一段 6 秒样片、画风配方和渲染它的 C++ 代码，另附一个「代码转视频」Agent skill。<br>
<sub>630 animation styles, each with a six-second film, a look recipe and the C++ that rendered it, plus a Code to Video agent skill.</sub><br>
@Peter Gostev
<br><a href="https://github.com/petergpt/cpp-3d-styles">原帖</a>
</td>
<td width="33%" valign="top">
<a id="davidondrej-gpt-review-skill"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://github.com/davidondrej/skills">gpt-review：找第二意见的代码审查 skill</a></b><br>
一组 Agent skill；其中 gpt-review 会另起一个 GPT‑6.3 Astra 做独立代码审查，原样返回结果。<br>
<sub>A set of agent skills; gpt-review launches an independent GPT‑6.3 Astra code review and returns it as is.</sub><br>
@David Ondrej
<br><a href="https://github.com/davidondrej/skills">原帖</a>
</td>
<td width="33%" valign="top">
<a id="directing-a-launch-video"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://x.com/dkundel/status/2131522632688291959">指挥 GPT‑6.3 Astra 给自己做发布视频</a></b><br>
一位 OpenAI 开发者体验工程师的长文：创意简报、HyperFrames 动效库，以及在同一个 Codex 线程里一轮轮给反馈的过程。<br>
<sub>An article by an OpenAI developer-experience engineer: the concept brief, a HyperFrames motion library, and the rounds of feedback in one Codex thread.</sub><br>
@Dominik Kundel
<br><a href="https://x.com/dkundel/status/2131522632688291959">原帖</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="migrate-to-responses"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://developers.openai.com/api/docs/guides/migrate-to-responses">迁移到 Responses API</a></b><br>
Chat Completions 如何对应到 Responses。示例使用 gpt-6.3-astra。<br>
<sub>How Chat Completions maps onto Responses. The examples use gpt-6.3-astra.</sub><br>
<a href="https://openai.com">@OpenAI</a>
<br><a href="https://developers.openai.com/api/docs/guides/migrate-to-responses">原帖</a>
</td>
<td width="33%" valign="top">
<a id="migration-guide-audit-prompt"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://x.com/Voxyz_ai/status/2131467351472365956">6.3 官方指南速读，附一段自查提示词</a></b><br>
把官方迁移指南浓缩成要点（持续模式、音视频、去掉的 Pro 和 Ultrafast 模式），再给一段对照它检查你现有配置的提示词。<br>
<sub>The migration guide boiled down (persistent mode, audio and video, the removed Pro and Ultrafast modes) and a prompt that checks your setup against it.</sub><br>
@Vox
<br><a href="https://x.com/Voxyz_ai/status/2131467351472365956">原帖</a>
</td>
<td width="33%" valign="top">
<a id="music-practice-with-audio-video"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://x.com/sound4movement/status/2131466762399162531">用 6.3 的听觉练琴</a></b><br>
早期测试组里一位音乐人的长文：练琴反馈、他自己做的练耳工具，以及根据演奏视频做的手部和钢琴机械 Blender 动画。<br>
<sub>An article by a musician from the early test group: practice feedback, ear-training tools he built, and Blender animations of hands and piano action made from performance video.</sub><br>
@Michael Wall
<br><a href="https://x.com/sound4movement/status/2131466762399162531">原帖</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="two-prompts-sutro-baths"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://x.com/sharifshameem/status/2131472455046930477">苏特罗浴场 Blender 场景背后的两句提示词</a></b><br>
作者讲做法：一句让模型复原建筑，第二句让它一直改到像照片为止。他的 X 简介写着在 OpenAI 工作。<br>
<sub>The author explains the method: one prompt to recreate the building, a second telling the model to keep improving it until it looked photorealistic. His X bio says he works at Ope…</sub><br>
@Sharif Shameem
<br><a href="https://x.com/sharifshameem/status/2131472455046930477">原帖</a>
</td>
<td width="33%" valign="top"></td>
<td width="33%" valign="top"></td>
</tr>
</table>

[全部 7 条](works/tutorials.zh-CN.md)

<a id="benchmarks"></a>

## 基准与评测

评测和基准。分数属于原作者或评测方，不是这份清单测的。 这里先列 9 条，共 11 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="arena-webdev-6-3"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://x.com/arena/status/2131473765905363080">Arena：Code Arena WebDev 第一</a></b><br>
按人们在两个模型作品之间的投票，GPT‑6.3 Astra（Max）在 WebDev 榜上以 1829 分排第一。<br>
<sub>From people voting between two models’ builds, GPT‑6.3 Astra (Max) ranked first on the WebDev board with 1829 points.</sub><br>
@Arena
<br><a href="https://x.com/arena/status/2131473765905363080">原帖</a>
</td>
<td width="33%" valign="top">
<a id="artificial-analysis-6-3"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence">Artificial Analysis：智能指数结果</a></b><br>
第三方实测：max 档 64 分，比 Claude Fable 5.2 低 1 分，每个任务约 $6.13，附各项分数，幻觉率比 6.2 高。<br>
<sub>Independent runs: 64 at max effort, one point behind Claude Fable 5.2, about $6.13 per task, per-eval scores, and a higher hallucination rate than 6.2.</sub><br>
<a href="https://artificialanalysis.ai">@Artificial Analysis</a>
<br><a href="https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence">原帖</a>
</td>
<td width="33%" valign="top">
<a id="bug-hunt-bench"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://github.com/phuryn/bug-hunt-bench">Bug Hunt Bench</a></b><br>
两个真实生产仓库里的 105 个 bug；GPT‑6.3 Astra（max）以 64.7 分领先，附每次运行的时间和花费。<br>
<sub>105 real bugs in two production repositories; GPT‑6.3 Astra at max effort leads with 64.7, with the time and cost of each run.</sub><br>
@phuryn
<br><a href="https://github.com/phuryn/bug-hunt-bench">原帖</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="clocktower-eval"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://github.com/dwarkeshsp/clocktower">Blood on the Clocktower 评测</a></b><br>
社交推理桌游评测；发布当天打了 226 局，GPT‑6.3 Astra 排第一。<br>
<sub>A social-deduction game eval; GPT‑6.3 Astra tops the table after 226 games played on release day.</sub><br>
@Dwarkesh Patel
<br><a href="https://github.com/dwarkeshsp/clocktower">原帖</a>
</td>
<td width="33%" valign="top">
<a id="coderabbit-code-review-6-3"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://www.coderabbit.ai/blog/gpt-6-3-astra-code-review">CodeRabbit：用 6.3 做代码审查</a></b><br>
在 69 个已知开源 bug 上的审查测试：两次分别抓到 65.2% 和 72.5%，评论准确率从 6.2 的 12.2% 升到 31.5%。<br>
<sub>A review test on 69 known open-source bugs: it caught 65.2% and 72.5% in two runs, and comment precision rose from 12.2% (6.2) to 31.5%.</sub><br>
@CodeRabbit
<br><a href="https://www.coderabbit.ai/blog/gpt-6-3-astra-code-review">原帖</a>
</td>
<td width="33%" valign="top">
<a id="lechmazur-nyt-connections"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://github.com/lechmazur/nyt-connections">NYT Connections 评测</a></b><br>
940 道加了干扰词的 NYT Connections 谜题；GPT‑6.3 Astra（high）得分 98.58%。<br>
<sub>940 NYT Connections puzzles with extra trick words; GPT‑6.3 Astra (high) scores 98.58%.</sub><br>
@Lech Mazur
<br><a href="https://github.com/lechmazur/nyt-connections">原帖</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="lechmazur-writing"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://github.com/lechmazur/writing">创意写作评测</a></b><br>
故事必须用上 10 个指定元素；GPT‑6.3 Astra（high）排第一。<br>
<sub>Stories must use ten required elements; GPT‑6.3 Astra (high) ranks first.</sub><br>
@Lech Mazur
<br><a href="https://github.com/lechmazur/writing">原帖</a>
</td>
<td width="33%" valign="top">
<a id="nagi-bench"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://github.com/nagi-studio/nagi-bench">NAGI Bench：同一提示词，多个模型</a></b><br>
同一段提示词交给不同模型和框架，产出可以直接打开对比，其中有 35 次 GPT‑6.3 Astra 在 Codex CLI 里的运行。<br>
<sub>The same prompt across models and harnesses, with runnable outputs side by side, including 35 GPT‑6.3 Astra runs in Codex CLI.</sub><br>
@NAGI STUDIO
<br><a href="https://github.com/nagi-studio/nagi-bench">原帖</a>
</td>
<td width="33%" valign="top">
<a id="pelecanus"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://github.com/niaonao/pelecanus">Pelecanus：各模型做的同一个 3D 场景</a></b><br>
各模型做的 three.js「鹈鹕骑车」场景合集，12 月 12 日加入了 GPT‑6.3 Astra Ultra 和 Max 两版。<br>
<sub>A gallery of three.js “pelican riding a bicycle” scenes from many models, with GPT‑6.3 Astra Ultra and Max builds added on Dec 12.</sub><br>
@niaonao
<br><a href="https://github.com/niaonao/pelecanus">原帖</a>
</td>
</tr>
</table>

[全部 11 条](works/benchmarks.zh-CN.md)

<a id="comparisons"></a>

## 对比

同一任务、多个模型的对照。 这里先列 9 条，共 395 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="motion-so-025830"></a>
<a href="https://x.com/motion_so/status/2131491238235025830"><img src="assets/previews/motion-so-025830.gif" width="240" alt="视频剪辑对比：Astra、GPT-6.2、Opus 5.5"></a>
<br><a href="https://video.twimg.com/amplify_video/2131491206672842752/vid/avc1/640x360/FaVxXAq8XOR1Qqcv.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/motion_so/status/2131491238235025830">视频剪辑对比：Astra、GPT-6.2、Opus 5.5</a></b><br>
一段 78 秒的对比，三个模型做视频剪辑，都在 Motion 环境里运行。<br>
<sub>A 78-second comparison of three models on video editing, all run in the Motion harness.</sub><br>
<a href="https://x.com/motion_so">@motion_so</a>
<br><a href="https://x.com/motion_so/status/2131491238235025830">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131491206672842752/vid/avc1/640x360/FaVxXAq8XOR1Qqcv.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="backplaneworks-888772"></a>
<a href="https://x.com/BackplaneWorks/status/2131511128861888772"><img src="assets/previews/backplaneworks-888772.gif" width="240" alt="Astra 与其他顶尖模型的对比"></a>
<br><a href="https://video.twimg.com/amplify_video/2131510699100651520/vid/avc1/720x720/smLKMWytpb5tNvz_.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/BackplaneWorks/status/2131511128861888772">Astra 与其他顶尖模型的对比</a></b><br>
一段 69 秒对比，把 Astra 与包括 Claude Fable 在内的其他领先模型比较，对比页面在 Backplane 里设计。<br>
<sub>A 69-second comparison of Astra with other leading models including Claude Fable, with the comparison designed in Backplane.</sub><br>
<a href="https://x.com/BackplaneWorks">@BackplaneWorks</a>
<br><a href="https://x.com/BackplaneWorks/status/2131511128861888772">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131510699100651520/vid/avc1/720x720/smLKMWytpb5tNvz_.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="liu8in-397812"></a>
<a href="https://x.com/liu8in/status/2131468278065397812"><img src="assets/previews/liu8in-397812.gif" width="240" alt="参考视频对比：Astra 对 Opus 5.5"></a>
<br><a href="https://video.twimg.com/amplify_video/2131468061320581120/vid/avc1/720x1280/BS-FsMjyOQmW_kHW.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/liu8in/status/2131468278065397812">参考视频对比：Astra 对 Opus 5.5</a></b><br>
一段 31 秒并排对比，两个模型复现另一账号的参考视频；作者说 Astra 遥遥领先。<br>
<sub>A 31-second side-by-side of both models recreating a reference video from another account; the author says Astra won by a wide margin.</sub><br>
<a href="https://x.com/liu8in">@liu8in</a>
<br><a href="https://x.com/liu8in/status/2131468278065397812">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131468061320581120/vid/avc1/720x1280/BS-FsMjyOQmW_kHW.mp4">视频</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="kunchenguid-783486"></a>
<a href="https://x.com/kunchenguid/status/2131960149325783486"><img src="assets/previews/kunchenguid-783486.gif" width="240" alt="两小时编程实战：Astra 对 Fable 5.2"></a>
<br><a href="https://video.twimg.com/amplify_video/2131943939603382272/vid/avc1/640x360/eUCHZYt8Sh9tQh_Y.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/kunchenguid/status/2131960149325783486">两小时编程实战：Astra 对 Fable 5.2</a></b><br>
一场两小时的连续编程对比，两个模型正面较量，从头到尾在 Cloudflare 上线网站并做一个代理技能。<br>
<sub>A two-hour continuous session comparing both models head to head, launching a Cloudflare site end to end and building an agent skill.</sub><br>
<a href="https://x.com/kunchenguid">@kunchenguid</a>
<br><a href="https://x.com/kunchenguid/status/2131960149325783486">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131943939603382272/vid/avc1/640x360/eUCHZYt8Sh9tQh_Y.mp4">视频</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="emollick-802165"></a>
<a href="https://x.com/emollick/status/2131471744556802165"><img src="assets/previews/emollick-802165.gif" width="240" alt="早期体验：GPT-6.3 Astra 对 GPT-6.2"></a>
<br><a href="https://video.twimg.com/amplify_video/2131471142825144320/vid/avc1/640x360/h8E-5H4easd56xCs.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/emollick/status/2131471744556802165">早期体验：GPT-6.3 Astra 对 GPT-6.2</a></b><br>
一段 38 秒视频，配作者的早期测试感受：Astra 比 GPT-6.2 更好控制，用起来更舒服。<br>
<sub>A 38-second clip alongside the author's early testing, saying Astra is more steerable and far more pleasant to use than GPT-6.2.</sub><br>
<a href="https://x.com/emollick">@emollick</a>
<br><a href="https://x.com/emollick/status/2131471744556802165">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131471142825144320/vid/avc1/640x360/h8E-5H4easd56xCs.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="0chob-712981"></a>
<a href="https://x.com/0chob/status/2130723847787712981"><img src="assets/previews/0chob-712981.gif" width="240" alt="圣诞夜红色跑车：Astra 对 Opus 5.6"></a>
<br><a href="https://video.twimg.com/amplify_video/2130687117881647104/vid/avc1/720x900/lJvXw7Ed1Tw_k3yp.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/0chob/status/2130723847787712981">圣诞夜红色跑车：Astra 对 Opus 5.6</a></b><br>
两个模型用同一提示词：用 Three.js 做 20 秒红色跑车圣诞夜回家；作者认为 Astra 的画面好得多。<br>
<sub>Two models given one Three.js prompt for a 20-second red supercar heading home at Christmas; the author says Astra looks far better.</sub><br>
<a href="https://x.com/0chob">@0chob</a>
<br><a href="https://x.com/0chob/status/2130723847787712981">原帖</a> · <a href="https://video.twimg.com/amplify_video/2130687117881647104/vid/avc1/720x900/lJvXw7Ed1Tw_k3yp.mp4">视频</a> · 2026-12-09
<details><summary>提示词</summary><p>a red supercar driving home on christmas night. three.js, 20 seconds</p></details>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="hhajiminb-039480"></a>
<a href="https://x.com/HHAJIMINB/status/2129348166936039480"><img src="assets/previews/hhajiminb-039480.gif" width="240" alt="GPT-6.3 Astra 与 Opus 5.6 的实测对比"></a>
<br><a href="https://video.twimg.com/amplify_video/2129304467287748608/vid/avc1/720x900/L12btOB8XZzDclF5.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/HHAJIMINB/status/2129348166936039480">GPT-6.3 Astra 与 Opus 5.6 的实测对比</a></b><br>
一段 21 秒的并排对比，作者说 GPT-6.3 Astra 明显领先，但没说明具体任务。<br>
<sub>A 21-second side-by-side; the author says the gap favoured GPT-6.3 Astra, though the post doesn't state the task.</sub><br>
<a href="https://x.com/HHAJIMINB">@HHAJIMINB</a>
<br><a href="https://x.com/HHAJIMINB/status/2129348166936039480">原帖</a> · <a href="https://video.twimg.com/amplify_video/2129304467287748608/vid/avc1/720x900/L12btOB8XZzDclF5.mp4">视频</a> · 2026-12-05
</td>
<td width="33%" valign="top">
<a id="remake___-282207"></a>
<a href="https://x.com/Remake___/status/2132737027045282207"><img src="https://pbs.twimg.com/media/HZkAUMmbwAEnMc0.jpg" width="240" alt="Blender 建模一次成型测试：Astra 对比 DeepSeek"></a>
<br>
<b><a href="https://x.com/Remake___/status/2132737027045282207">Blender 建模一次成型测试：Astra 对比 DeepSeek</a></b><br>
一次 Blender 建模对比测试，每个模型只收到一次提示词，自己渲染、检查和修改，比较 GPT-6.3 Astra（Extra）和 DeepSeek-V4.1-Flash。<br>
<sub>A one-shot Blender modeling comparison in which each model renders, reviews and revises on its own, comparing GPT-6.3 Astra (Extra) with DeepSeek-V4.1-Flash.</sub><br>
<a href="https://x.com/Remake___">@Remake___</a>
<br><a href="https://x.com/Remake___/status/2132737027045282207">原帖</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="bilalgreyrat-711576"></a>
<a href="https://x.com/BilalGreyrat/status/2131612662324711576"><img src="assets/previews/bilalgreyrat-711576.gif" width="240" alt="同提示词对比 Fable 5.2 与 Astra"></a>
<br><a href="https://video.twimg.com/amplify_video/2131492966506074112/vid/avc1/720x810/87E9M7ym8QVRO9qM.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/BilalGreyrat/status/2131612662324711576">同提示词对比 Fable 5.2 与 Astra</a></b><br>
一段 65 秒的并排对比，两个模型用同一提示词，帖子没说提示词；作者说 OpenAI 回来了。<br>
<sub>A 65-second side-by-side of both models on the same prompt, which the post doesn't state; the author says OpenAI is back.</sub><br>
<a href="https://x.com/BilalGreyrat">@BilalGreyrat</a>
<br><a href="https://x.com/BilalGreyrat/status/2131612662324711576">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131492966506074112/vid/avc1/720x810/87E9M7ym8QVRO9qM.mp4">视频</a> · 2026-12-12
</td>
</tr>
</table>

[全部 395 条](works/comparisons.zh-CN.md)

<a id="tools"></a>

## 工具与集成

客户端、SDK 和集成。 这里先列 9 条，共 11 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="beyondctx-368430"></a>
<a href="https://x.com/BeyondCtx/status/2132664442106368430"><img src="assets/previews/beyondctx-368430.gif" width="240" alt="live2D-creator：把插画变成 Live2D 模型的 Skill"></a>
<br><a href="https://video.twimg.com/amplify_video/2132578542668136448/vid/avc1/640x360/bxh4wbL1pFyxGGkA.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/BeyondCtx/status/2132664442106368430">live2D-creator：把插画变成 Live2D 模型的 Skill</a></b><br>
开源 Agent Skill「live2D-creator」，帮助 GPT-6.3 Astra 从一张插画规划分层、拆分图层并建立初始 Live2D 绑定，示例是一个会眨眼的龙娘模型。<br>
<sub>An open-source Agent Skill, live2D-creator, that helps GPT-6.3 Astra plan layers, separate them and build an initial Live2D rig from a single illustration, shown with a blinking d…</sub><br>
<a href="https://x.com/BeyondCtx">@BeyondCtx</a>
<br><a href="https://x.com/BeyondCtx/status/2132664442106368430">原帖</a> · <a href="https://video.twimg.com/amplify_video/2132578542668136448/vid/avc1/640x360/bxh4wbL1pFyxGGkA.mp4">视频</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="a-fable-of-codexes"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://github.com/jvogan/a-fable-of-codexes">A Fable of Codexes：Claude 指挥一队 6.3 Codex 工人</a></b><br>
一组 Claude Code skill：让 Claude Fable 5.2 拆分任务，派给并行跑 GPT‑6.3 Astra 的 Codex 工人，每次合并前都有审查。<br>
<sub>Claude Code skills in which Claude Fable 5.2 plans the work and hands it to parallel Codex workers running GPT‑6.3 Astra, with a review before each merge.</sub><br>
@jvogan
<br><a href="https://github.com/jvogan/a-fable-of-codexes">原帖</a>
</td>
<td width="33%" valign="top">
<a id="antigravity-codex-worker"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://github.com/lbc9168/antigravity-codex-worker">antigravity-codex-worker</a></b><br>
一个 Antigravity skill：把本地 Codex CLI 当作沙箱里的工人来调用，默认用 GPT‑6.3 Astra、medium 推理强度。<br>
<sub>An Antigravity skill that runs the local Codex CLI as a sandboxed worker, using GPT‑6.3 Astra at medium effort by default.</sub><br>
@lbc9168
<br><a href="https://github.com/lbc9168/antigravity-codex-worker">原帖</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="chatgpt"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://chatgpt.com/">ChatGPT</a></b><br>
发布说明写明，Plus、Pro、Business、Edu、Enterprise 会在这里用上 GPT-6.3 Astra。<br>
<sub>The launch post says GPT-6.3 Astra is rolling out here for Plus, Pro, Business, Edu, and Enterprise.</sub><br>
<a href="https://openai.com">@OpenAI</a>
<br><a href="https://chatgpt.com/">原帖</a>
</td>
<td width="33%" valign="top">
<a id="chatgpt-codex"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://chatgpt.com/codex">ChatGPT 里的 Codex</a></b><br>
ChatGPT 中的 Codex 产品页。<br>
<sub>Codex product page in ChatGPT.</sub><br>
<a href="https://openai.com">@OpenAI</a>
<br><a href="https://chatgpt.com/codex">原帖</a>
</td>
<td width="33%" valign="top">
<a id="math-to-manim"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://github.com/HarleyCoops/Math-To-Manim">Math-To-Manim：数学动画，附 6.3 部署包</a></b><br>
从文字生成 Manim 数学和物理动画的流水线；GPT‑6.3 Astra 版负责梳理概念、画分镜、检查渲染结果。<br>
<sub>A text-to-Manim pipeline for math and physics animations; its GPT‑6.3 Astra package plans the concepts, storyboards them and checks the renders.</sub><br>
@HarleyCoops
<br><a href="https://github.com/HarleyCoops/Math-To-Manim">原帖</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="openai-codex-cli"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://github.com/openai/codex">Codex CLI</a></b><br>
OpenAI 开源的编程 Agent；0.177.3 版起默认模型就是 GPT‑6.3 Astra。<br>
<sub>OpenAI’s open-source coding agent; from release 0.177.3 its default model is GPT‑6.3 Astra.</sub><br>
<a href="https://openai.com">@OpenAI</a>
<br><a href="https://github.com/openai/codex">原帖</a>
</td>
<td width="33%" valign="top">
<a id="openai-node"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://github.com/openai/openai-node">openai-node</a></b><br>
API 示例使用的官方 Node.js SDK。<br>
<sub>Official Node.js SDK used in the API examples.</sub><br>
<a href="https://github.com/openai">@openai</a>
<br><a href="https://github.com/openai/openai-node">原帖</a>
</td>
<td width="33%" valign="top">
<a id="openai-python"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://github.com/openai/openai-python">openai-python</a></b><br>
API 示例使用的官方 Python SDK。<br>
<sub>Official Python SDK used in the API examples.</sub><br>
<a href="https://github.com/openai">@openai</a>
<br><a href="https://github.com/openai/openai-python">原帖</a>
</td>
</tr>
</table>

[全部 11 条](works/tools.zh-CN.md)

<a id="official"></a>

## 官方资料

OpenAI 自己的页面。 这里先列 9 条，共 22 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="gpt-6-3-astra-launch-film"></a>
<a href="https://x.com/OpenAI/status/2131466959531442389"><img src="https://pbs.twimg.com/media/HZSqUCta8AA8gsE.jpg" width="240" alt="6.3 Astra 自己做的发布片"></a>
<br>
<b><a href="https://x.com/OpenAI/status/2131466959531442389">6.3 Astra 自己做的发布片</a></b><br>
OpenAI 给这个模型做的发布片。OpenAI 说片子是模型自己从头做到尾的。我们没找到公开的制作过程，也不知道人参与了多少。<br>
<sub>OpenAI's launch film for the model. OpenAI says the model made it end to end. We have not found a public account of how it was made, or how much people steered it.</sub><br>
<a href="https://x.com/OpenAI">@OpenAI</a>
<br><a href="https://x.com/OpenAI/status/2131466959531442389">原帖</a> · <a href="https://openai.com/index/introducing-gpt-6-3-astra">演示</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="openaidevs-945381"></a>
<a href="https://x.com/OpenAIDevs/status/2131467777986945381"><img src="https://pbs.twimg.com/media/HZR-9F9bcAADf1_.jpg" width="240" alt="GPT-6.3 Astra 官方发布视频"></a>
<br>
<b><a href="https://x.com/OpenAIDevs/status/2131467777986945381">GPT-6.3 Astra 官方发布视频</a></b><br>
OpenAI Devs 发布的 76 秒介绍视频，称 GPT-6.3 Astra 是面向编程、设计和专业工作的新旗舰模型。<br>
<sub>A 76-second launch video from @OpenAIDevs presenting GPT-6.3 Astra as its top model for coding, design and professional work.</sub><br>
<a href="https://x.com/OpenAIDevs">@OpenAIDevs</a>
<br><a href="https://x.com/OpenAIDevs/status/2131467777986945381">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="chatgpt-140040"></a>
<a href="https://x.com/ChatGPT/status/2131482018211140040"><img src="assets/previews/chatgpt-140040.gif" width="240" alt="ChatGPT 官方的新旧模型对比"></a>
<br><a href="https://video.twimg.com/amplify_video/2131481596868100097/vid/avc1/640x360/LJyvOU6LzVFVN900.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/ChatGPT/status/2131482018211140040">ChatGPT 官方的新旧模型对比</a></b><br>
ChatGPT 官方账号的 49 秒视频，对比 GPT-6.3 Astra 与 GPT-6.2，附演示链接，没说比的是什么任务。<br>
<sub>A 49-second video from the ChatGPT account setting GPT-6.3 Astra against GPT-6.2, with a demo link; the post doesn't say what task they were given.</sub><br>
<a href="https://x.com/ChatGPT">@ChatGPT</a>
<br><a href="https://x.com/ChatGPT/status/2131482018211140040">原帖</a> · <a href="https://openai.com/index/introducing-gpt-6-3-astra">演示</a> · <a href="https://video.twimg.com/amplify_video/2131481596868100097/vid/avc1/640x360/LJyvOU6LzVFVN900.mp4">视频</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="openai-823298"></a>
<a href="https://x.com/OpenAI/status/2131478217202823298"><img src="https://pbs.twimg.com/media/HZSqgcpa8AAqene.jpg" width="240" alt="OpenAI 演示 Astra 感知动作和声音"></a>
<br>
<b><a href="https://x.com/OpenAI/status/2131478217202823298">OpenAI 演示 Astra 感知动作和声音</a></b><br>
OpenAI 发布的 75 秒视频，演示 GPT-6.3 Astra 直接感知画面里的动作和声音，OpenAI 称这是首次做到。<br>
<sub>A 75-second video from OpenAI showing GPT-6.3 Astra taking in motion and sound directly, which OpenAI says its models could not do before.</sub><br>
<a href="https://x.com/OpenAI">@OpenAI</a>
<br><a href="https://x.com/OpenAI/status/2131478217202823298">原帖</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="chatgpt-703535"></a>
<a href="https://x.com/ChatGPT/status/2131516978896703535"><img src="assets/previews/chatgpt-703535.gif" width="240" alt="ChatGPT 官方转发的社区作品集锦"></a>
<br><a href="https://video.twimg.com/amplify_video/2131516150018404352/vid/avc1/640x360/BrA18fuxUgt06kby.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/ChatGPT/status/2131516978896703535">ChatGPT 官方转发的社区作品集锦</a></b><br>
ChatGPT 官方账号发布的 60 秒集锦，展示大家用该模型做的作品，带声音。<br>
<sub>A 60-second reel from the ChatGPT account of things people built with the model, with sound; the post names GPT-6.2 for comparison.</sub><br>
<a href="https://x.com/ChatGPT">@ChatGPT</a>
<br><a href="https://x.com/ChatGPT/status/2131516978896703535">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131516150018404352/vid/avc1/640x360/BrA18fuxUgt06kby.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="openaidevs-729453"></a>
<a href="https://x.com/OpenAIDevs/status/2131497013447729453"><img src="https://pbs.twimg.com/media/HZSZUR3WoAALTJA.jpg" width="240" alt="Codex 与 API 的音视频理解"></a>
<br>
<b><a href="https://x.com/OpenAIDevs/status/2131497013447729453">Codex 与 API 的音视频理解</a></b><br>
OpenAI Devs 的 151 秒视频，带演示，介绍模型在 Codex 以及 Responses 和 Agents 两个 API 中理解音频与视频。<br>
<sub>A 151-second OpenAI Devs video with demos of the model taking in audio and video, in Codex and in two of the company's APIs.</sub><br>
<a href="https://x.com/OpenAIDevs">@OpenAIDevs</a>
<br><a href="https://x.com/OpenAIDevs/status/2131497013447729453">原帖</a> · <a href="https://developers.openai.com/api/docs/guides/audio-understanding">演示</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="openaidevs-320247"></a>
<a href="https://x.com/OpenAIDevs/status/2131467829304320247"><img src="https://pbs.twimg.com/media/HZR_MAia4AAVZ_z.jpg" width="240" alt="Codex 与 API 的 Persistent 模式"></a>
<br>
<b><a href="https://x.com/OpenAIDevs/status/2131467829304320247">Codex 与 API 的 Persistent 模式</a></b><br>
OpenAI Devs 的 17 秒演示，介绍 persistent 模式：可设定期限，也可让模型不间断工作到任务完成，附演示。<br>
<sub>A 17-second OpenAI Devs demo of persistent mode, letting the model work to a deadline or without interruption until done; demo linked.</sub><br>
<a href="https://x.com/OpenAIDevs">@OpenAIDevs</a>
<br><a href="https://x.com/OpenAIDevs/status/2131467829304320247">原帖</a> · <a href="https://openai.com/index/introducing-gpt-6-3-astra">演示</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="chatgpt-882591"></a>
<a href="https://x.com/ChatGPT/status/2131482222347882591"><img src="assets/previews/chatgpt-882591.gif" width="240" alt="ChatGPT 官方介绍协作能力的视频"></a>
<br><a href="https://video.twimg.com/amplify_video/2131482020492824576/vid/avc1/480x360/GBvj_0tHubi0HPA7.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/ChatGPT/status/2131482222347882591">ChatGPT 官方介绍协作能力的视频</a></b><br>
ChatGPT 官方的 28 秒视频，介绍该模型更快、更善于协作，沟通清晰并能用好上下文。<br>
<sub>A 28-second ChatGPT video presenting the model as faster and a better collaborator that communicates clearly and uses your context.</sub><br>
<a href="https://x.com/ChatGPT">@ChatGPT</a>
<br><a href="https://x.com/ChatGPT/status/2131482222347882591">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131482020492824576/vid/avc1/480x360/GBvj_0tHubi0HPA7.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="openaidevs-233146"></a>
<a href="https://x.com/OpenAIDevs/status/2131467944186233146"><img src="https://pbs.twimg.com/media/HZR_ejSaEAEOpl9.jpg" width="240" alt="直接把音频当 token 处理"></a>
<br>
<b><a href="https://x.com/OpenAIDevs/status/2131467944186233146">直接把音频当 token 处理</a></b><br>
OpenAI Devs 的 75 秒演示，模型像处理文本和图像一样直接把音频当作 token 处理，附演示链接。<br>
<sub>A 75-second OpenAI Devs demo of the model handling audio directly as tokens, as it does text and images. Demo linked.</sub><br>
<a href="https://x.com/OpenAIDevs">@OpenAIDevs</a>
<br><a href="https://x.com/OpenAIDevs/status/2131467944186233146">原帖</a> · <a href="https://openai.com/index/introducing-gpt-6-3-astra">演示</a> · 2026-12-11
</td>
</tr>
</table>

[全部 22 条](works/official.zh-CN.md)

<a id="community"></a>

## 社区与动态

别人写的笔记和报道。 这里先列 9 条，共 12 条。

<table>
<tr>
<td width="33%" valign="top">
<a id="topgamerely-090747"></a>
<a href="https://x.com/topgamerely/status/2131538301098090747"><img src="assets/previews/topgamerely-090747.gif" width="240" alt="xQc 谈 GPT-6.3 Astra 的片段"></a>
<br><a href="https://video.twimg.com/ext_tw_video/2131538274065809408/pu/vid/avc1/640x360/sW_wz0Yh0sSrTNUs.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/topgamerely/status/2131538301098090747">xQc 谈 GPT-6.3 Astra 的片段</a></b><br>
主播 xQc 的 54 秒片段，他说自己已用上这个模型并刷着公司卡；这是反应视频，不是作品。<br>
<sub>A 54-second clip of streamer xQc saying he loaded the model and put the company card to work; it is a reaction, not a work.</sub><br>
<a href="https://x.com/topgamerely">@topgamerely</a>
<br><a href="https://x.com/topgamerely/status/2131538301098090747">原帖</a> · <a href="https://video.twimg.com/ext_tw_video/2131538274065809408/pu/vid/avc1/640x360/sW_wz0Yh0sSrTNUs.mp4">视频</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="the0129-814148"></a>
<a href="https://x.com/THE0129/status/2131930575191814148"><img src="assets/previews/the0129-814148.gif" width="240" alt="用一天后的评价与一支 2 分钟视频"></a>
<br><a href="https://video.twimg.com/amplify_video/2131929993831952384/vid/avc1/640x360/DrvEkvWRp1y8Ql6s.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/THE0129/status/2131930575191814148">用一天后的评价与一支 2 分钟视频</a></b><br>
作者用一天后的感受，并与其他订阅比较，附一段视频；作者说是在 Ultra 下做的 2 分钟视频，用的 token 很少。<br>
<sub>The author's day-one impressions compared with other subscriptions, plus a clip they say is a two-minute video made on Ultra with very few tokens.</sub><br>
<a href="https://x.com/THE0129">@THE0129</a>
<br><a href="https://x.com/THE0129/status/2131930575191814148">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131929993831952384/vid/avc1/640x360/DrvEkvWRp1y8Ql6s.mp4">视频</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="ernest-goe-358915"></a>
<a href="https://x.com/ernest_goe/status/2131600379217358915"><img src="assets/previews/ernest-goe-358915.gif" width="240" alt="Medium 模式下的 Astra 测评"></a>
<br><a href="https://video.twimg.com/amplify_video/2131600325471883264/vid/avc1/540x360/WW6NBtZ5zzuF6Mfq.mp4" title="播放原视频"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/ernest_goe/status/2131600379217358915">Medium 模式下的 Astra 测评</a></b><br>
一段 16 秒测试；作者说在 Medium 模式下用了 7 分 6 秒，占 5 小时额度的 7%。<br>
<sub>A 16-second test; the author says it took 7 minutes 6 seconds on Medium mode and 7% of the 5-hour quota.</sub><br>
<a href="https://x.com/ernest_goe">@ernest_goe</a>
<br><a href="https://x.com/ernest_goe/status/2131600379217358915">原帖</a> · <a href="https://video.twimg.com/amplify_video/2131600325471883264/vid/avc1/540x360/WW6NBtZ5zzuF6Mfq.mp4">视频</a> · 2026-12-12
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="every-vibe-check-6-3"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://every.to/vibe-check/gpt-6-3">Every Vibe Check：好，但还不够</a></b><br>
Every 的首日评测，和 Claude Opus 5.5、Fable 5.2 比写作、编程和 3D；全文要订阅，视频免费。<br>
<sub>Every’s day-one review against Claude Opus 5.5 and Fable 5.2 for writing, coding and 3D; the full text is for subscribers, the video is free.</sub><br>
@Katie Parrott (Every)
<br><a href="https://every.to/vibe-check/gpt-6-3">原帖</a>
</td>
<td width="33%" valign="top">
<a id="flavio-copes-deep-dive"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://flaviocopes.com/gpt-6-3-astra">Flavio Copes：上手深度实测</a></b><br>
和 6.2 并排实测：音视频 bug 报告、四个网页设计、四个带隐藏测试的编程题、API 速度和持续模式，附请求代码。<br>
<sub>Tests next to 6.2: a video and audio bug report, four web designs, four coding tasks with hidden tests, API speed and persistent mode, with request code.</sub><br>
@Flavio Copes
<br><a href="https://flaviocopes.com/gpt-6-3-astra">原帖</a>
</td>
<td width="33%" valign="top">
<a id="how-i-ai-claire-vo"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://www.lennysnewsletter.com/p/i-hated-gpt-62-gpt-63-astra-changed">How I AI：用 GPT‑6.3 Astra 的 72 小时</a></b><br>
早期测试的节目和文章，其中有一次 12 小时的持续模式运行：70 个子 Agent，删掉了近 25 万行代码。<br>
<sub>An episode and write-up from early access, including a 12-hour Persistent-mode run with 70 subagents that removed close to 250,000 lines of code.</sub><br>
@Claire Vo (How I AI)
<br><a href="https://www.lennysnewsletter.com/p/i-hated-gpt-62-gpt-63-astra-changed">原帖</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="latent-space-roundup"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://latent.space/p/ainews-template-substack-style-c0d3c3f9f64c1b07">Latent Space：发布日综述</a></b><br>
一篇长综述，把 OpenAI 的说法、第三方评测、上手评测和批评意见分开列，每条都附链接。<br>
<sub>A long roundup that keeps OpenAI’s claims, independent evals, hands-on reviews and critical takes apart, with a link for each.</sub><br>
@swyx (Latent Space)
<br><a href="https://latent.space/p/ainews-template-substack-style-c0d3c3f9f64c1b07">原帖</a>
</td>
<td width="33%" valign="top">
<a id="matt-shumer-review"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://somethingbig.ai/gpt-6-3-review">Matt Shumer：早期测试一周后的评测</a></b><br>
附 demo 的长评；夸了编程和 3D，也列了短板：容易提前收工、把难题做窄、替别人写东西写得一般。<br>
<sub>A long review with demos; it praises coding and 3D, and lists weak spots: stopping early, narrowing hard problems, and weak writing for other readers.</sub><br>
@Matt Shumer
<br><a href="https://somethingbig.ai/gpt-6-3-review">原帖</a>
</td>
<td width="33%" valign="top">
<a id="matthew-berman-early-notes"></a>
<p><em>无静帧预览</em></p>
<b><a href="https://x.com/MatthewBerman/status/2131467187487752305">Matthew Berman：早期测试笔记</a></b><br>
简短笔记：性格比 6.2 好、会反驳、擅长优化和 3D，但有时会对无关的本地文件太主动。<br>
<sub>Short notes: a better personality than 6.2, willing to push back, strong at optimization and 3D, and sometimes too eager with unrelated local files.</sub><br>
@Matthew Berman
<br><a href="https://x.com/MatthewBerman/status/2131467187487752305">原帖</a>
</td>
</tr>
</table>

[全部 12 条](works/community.zh-CN.md)

<a id="api"></a>

## 如何通过 API 调用

官方请求发到 `https://api.openai.com/v1`。新项目 OpenAI 建议用 [Responses API](https://developers.openai.com/api/reference/resources/responses/methods/create)。[Chat Completions](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create) 仍然可用，也是多数 OpenAI 兼容网关实现的那一种。官方模型 id 是 `gpt-6.3-astra`。

密钥放在 `OPENAI_API_KEY`。不要把密钥提交进仓库。

### curl

```bash
curl https://api.openai.com/v1/responses \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-6.3-astra",
    "input": "In one sentence, say hello."
  }'
```

### Python

```python
from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-6.3-astra",
    input="In one sentence, say hello.",
)
print(response.output_text)
```

包是 [openai-python](https://github.com/openai/openai-python)。

### Node.js

```javascript
import OpenAI from "openai";

const client = new OpenAI();

const response = await client.responses.create({
  model: "gpt-6.3-astra",
  input: "In one sentence, say hello.",
});

console.log(response.output_text);
```

包是 [openai-node](https://github.com/openai/openai-node)。这段是 ESM（`package.json` 里 `"type": "module"`，或用 `.mjs` 文件）。

### Chat Completions

同一个模型，用 `messages` 而不是 `input`。助手文本在 `choices[0].message.content`。

```bash
curl https://api.openai.com/v1/chat/completions \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-6.3-astra",
    "messages": [
      {"role": "user", "content": "In one sentence, say hello."}
    ]
  }'
```

### 持久推理

[持久推理](https://developers.openai.com/api/docs/guides/persistent-reasoning)在 Responses API 中仍是 beta，指南写明接口可能变化。把 `reasoning.experimental.persistent.deadline` 设为 `"24h"`（指南列出的唯一取值），带上托管的 `clock` 工具，并且不要设置推理力度。同一次请求里不能两者一起用。指南里的长时间示例还会把 `background` 设为 true。

```bash
curl https://api.openai.com/v1/responses \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-6.3-astra",
    "background": true,
    "input": "Draft a one-page pull-request checklist, then check it for contradictions.",
    "tools": [{ "type": "clock" }],
    "reasoning": { "experimental": { "persistent": { "deadline": "24h" } } }
  }'
```

### OpenAI 兼容聚合

也可以用 OpenAI 兼容的聚合服务，例如 [APIPod](https://www.apipod.ai)（模型 `codex/gpt-6.3-astra`，价格大约是官方的 20%）。默认仍用官方端点。这里只换 base URL、密钥和模型 id，并走 Chat Completions，因为这是兼容网关普遍实现的形状。

API 主机是 `https://api.apipod.ai`。OpenAI SDK 会自己在后面接 `/chat/completions`，所以 `base_url` / `baseURL` 写成 `https://api.apipod.ai/v1`。curl 直接请求 `https://api.apipod.ai/v1/chat/completions`。密钥放在 `Authorization: Bearer`（[身份认证](https://docs.apipod.ai/authentication)）。

```bash
curl https://api.apipod.ai/v1/chat/completions \
  -H "Authorization: Bearer $APIPOD_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "codex/gpt-6.3-astra",
    "messages": [
      {"role": "user", "content": "In one sentence, say hello."}
    ]
  }'
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["APIPOD_API_KEY"],
    base_url="https://api.apipod.ai/v1",
)

completion = client.chat.completions.create(
    model="codex/gpt-6.3-astra",
    messages=[{"role": "user", "content": "In one sentence, say hello."}],
)
print(completion.choices[0].message.content)
```

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.APIPOD_API_KEY,
  baseURL: "https://api.apipod.ai/v1",
});

const completion = await client.chat.completions.create({
  model: "codex/gpt-6.3-astra",
  messages: [{ role: "user", content: "In one sentence, say hello." }],
});

console.log(completion.choices[0].message.content);
```

<a id="contributing"></a>

## 贡献

直接提 pull request，或用 Issue 表单（提交作品、报告失效链接）。请先读 [CONTRIBUTING.zh-CN.md](CONTRIBUTING.zh-CN.md)。[English](CONTRIBUTING.md)。

这些页面是生成出来的。用 `python3 scripts/add_entry.py` 添加作品，它会更新 [data/works.jsonl](data/works.jsonl)，并重新生成本文件、[README.md](README.md) 和 [works/](works/) 下的页面。不要手改生成的列表。

<a id="license"></a>

## 许可证

[CC0 1.0 Universal](LICENSE)。清单正文贡献到公有领域。这里链出去的作品、提示词、图片和视频仍归作者。在法律允许的范围内，维护者放弃本仓库策展文本的版权及相关权利。另见 [CC0 摘要](https://creativecommons.org/publicdomain/zero/1.0/)。
