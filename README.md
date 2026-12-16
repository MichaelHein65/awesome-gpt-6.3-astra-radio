# Awesome GPT-6.3 Astra

[![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Last commit](https://img.shields.io/github/last-commit/cnych/awesome-gpt-6.3-astra)](https://github.com/cnych/awesome-gpt-6.3-astra/commits/main)

A curated bilingual list of works, prompts, tutorials, and API examples for OpenAI's GPT-6.3 Astra (`gpt-6.3-astra`).

**English** · [简体中文](README.zh-CN.md)

<a id="contents"></a>

## Contents

- [What is GPT-6.3 Astra](#what-is-gpt-6-3-astra)
- [Entry format](#entry-format)
- [Showcase](#showcase)
  - [Websites & UI](#websites-ui)
  - [Games](#games)
  - [3D & WebGL](#3d-webgl)
  - [Animation & Video](#animation-video)
  - [Data viz](#dataviz)
  - [Agents & Automation](#agents-automation)
  - [Creative coding](#creative-coding)
- [Use Cases](#use-cases)
- [Prompts](#prompts)
- [Tutorials & Guides](#tutorials)
- [Benchmarks & Evaluations](#benchmarks)
- [Comparisons](#comparisons)
- [Tools & Integrations](#tools)
- [Official Resources](#official)
- [Community & News](#community)
- [How to use GPT-6.3 Astra via API](#api)
- [Contributing](#contributing)
- [License](#license)

<a id="what-is-gpt-6-3-astra"></a>

## What is GPT-6.3 Astra

GPT-6.3 Astra is OpenAI's flagship model for hard projects. The [model page](https://developers.openai.com/api/docs/models/gpt-6.3-astra) calls it a reasoning model for complex coding, visual design, and research: it can follow a project's conventions, check its work, and try another approach when a check fails. The API model id is `gpt-6.3-astra`.

The [launch post](https://openai.com/index/introducing-gpt-6-3-astra/) says it is rolling out in ChatGPT and Codex for Plus, Pro, Business, Edu, and Enterprise plans, and in the API. That post introduces persistent mode, which can keep working for hours and sometimes for more than a day, plus native understanding of audio and video.

Figures below were read from the model page on 15 December 2026. If a live page disagrees with this list, trust the page and send a fix.

| | |
| --- | --- |
| Model id | `gpt-6.3-astra` |
| Context window | 1,050,000 tokens |
| Max input | 922,000 tokens |
| Max output | 128,000 tokens |
| Knowledge cutoff | 18 May 2026 |
| Input | Text, image, audio |
| Output | Text |
| Standard input | $8 / 1M tokens |
| Cached input | $0.40 / 1M tokens |
| Standard output | $40 / 1M tokens |

On that same page, requests above 272,000 input tokens use long-context rates for the whole request: input $16, cached input $0.80, and output $60 per 1M tokens. Batch is half the standard rate. Fast mode is twice the standard rate for the same context length. Cache-write prices are listed separately there.

Also from that page: reasoning effort can be `low`, `medium`, `high`, `xhigh`, or `max`, and you leave effort unset when using persistent reasoning. Fast mode is supported. Ultrafast mode is not. Fine-tuning is not supported. The Responses API tool list there includes web search, file search, image generation, code interpreter, computer use, MCP, and video understanding. Google Cloud uses the same model id. Rate limits depend on the usage tier.

The [Using GPT-6.3](https://developers.openai.com/api/docs/guides/latest-model) guide says this model does not support Pro mode or Ultrafast mode. Safety write-up: [system card](https://deploymentsafety.openai.com/gpt-6-3-astra).

<a id="entry-format"></a>

## Entry format

```text
- [Title](url) by [@author](profile-url) — one-line description. [Prompt](link)
```

The prompt is optional. A preview still must be the author's own image URL. Video cards include a ▶ control that opens the original video when the catalog has a direct file, and the original post otherwise. Featured cards on this page may show a short GIF instead of the still. Category pages keep the still. The pages render these fields as a three-column table. Rules: [CONTRIBUTING.md](CONTRIBUTING.md).

<a id="showcase"></a>

## Showcase

Works you can open or watch. Each shelf below shows a short list and links to the full page.

<a id="websites-ui"></a>

### Websites & UI

Sites, interfaces, and front-end work. Showing 9 of 86.

<table>
<tr>
<td width="33%" valign="top">
<a id="matteodotsui-561556"></a>
<a href="https://x.com/matteodotsui/status/2131776178218561556"><img src="assets/previews/matteodotsui-561556.gif" width="240" alt="A glass dark mode toggle"></a>
<br><a href="https://video.twimg.com/amplify_video/2131776092750913537/vid/avc1/640x360/NDgYpk_lS3agIJi_.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/matteodotsui/status/2131776178218561556">A glass dark mode toggle</a></b><br>
A dark mode switch with a glassy look and animated transition, shown in a 10-second clip; the author made it with GPT-6.3 Astra.<br>
<sub>一个玻璃质感的深色模式切换开关，配有过渡动效，10 秒演示视频，作者用 GPT-6.3 Astra 做成。</sub><br>
<a href="https://x.com/matteodotsui">@matteodotsui</a>
<br><a href="https://x.com/matteodotsui/status/2131776178218561556">Post</a> · <a href="https://video.twimg.com/amplify_video/2131776092750913537/vid/avc1/640x360/NDgYpk_lS3agIJi_.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="jaytel-738907"></a>
<a href="https://x.com/Jaytel/status/2131793906920738907"><img src="assets/previews/jaytel-738907.gif" width="240" alt="The Airbnb iOS app rebuilt in one shot"></a>
<br><a href="https://video.twimg.com/amplify_video/2131793141233487873/vid/avc1/720x1280/6cXwKo3--2x938tW.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/Jaytel/status/2131793906920738907">The Airbnb iOS app rebuilt in one shot</a></b><br>
A 39-second look at the Airbnb iOS app rebuilt; the author says it was one shot in Persistent mode, 46 minutes, no fast mode.<br>
<sub>一段 39 秒的演示，Airbnb iOS 应用被重建；作者说是 Persistent 模式一次生成、46 分钟、没开快速模式。</sub><br>
<a href="https://x.com/Jaytel">@Jaytel</a>
<br><a href="https://x.com/Jaytel/status/2131793906920738907">Post</a> · <a href="https://video.twimg.com/amplify_video/2131793141233487873/vid/avc1/720x1280/6cXwKo3--2x938tW.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="petergostev-349679"></a>
<a href="https://x.com/petergostev/status/2131482853779349679"><img src="assets/previews/petergostev-349679.gif" width="240" alt="630 reusable styles for C++ videos"></a>
<br><a href="https://video.twimg.com/amplify_video/2131482538837188608/vid/avc1/632x360/6ZwWqwDkSabw7dK5.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/petergostev/status/2131482853779349679">630 reusable styles for C++ videos</a></b><br>
A 43-second tour of a site and repository with 630 reusable styles for making C++ videos with the model; you can point an agent at the repo.<br>
<sub>一段 43 秒的介绍，网站和代码仓库里有 630 种可复用的风格，用来用 C++ 做视频，可让代理直接读取仓库。</sub><br>
<a href="https://x.com/petergostev">@petergostev</a>
<br><a href="https://x.com/petergostev/status/2131482853779349679">Post</a> · <a href="https://github.com/petergpt/cpp-3d-styles">Demo</a> · <a href="https://video.twimg.com/amplify_video/2131482538837188608/vid/avc1/632x360/6ZwWqwDkSabw7dK5.mp4">Video</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="notjazii-515461"></a>
<a href="https://x.com/notjazii/status/2131490904997515461"><img src="assets/previews/notjazii-515461.gif" width="240" alt="A 15-second motion design video with no outside assets"></a>
<br><a href="https://video.twimg.com/amplify_video/2131489280434585601/vid/avc1/640x360/6fr7ztFq0iQYQ5Xg.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/notjazii/status/2131490904997515461">A 15-second motion design video with no outside assets</a></b><br>
A motion design video the author says took about 15 minutes on xhigh, cost $4.36 in API and used no external assets or image generation.<br>
<sub>一段动效设计视频；作者说 xhigh 档约 15 分钟、API 花费 4.36 美元，没用外部素材或图像生成。</sub><br>
<a href="https://x.com/notjazii">@notjazii</a>
<br><a href="https://x.com/notjazii/status/2131490904997515461">Post</a> · <a href="https://video.twimg.com/amplify_video/2131489280434585601/vid/avc1/640x360/6fr7ztFq0iQYQ5Xg.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="amirhossein693-548196"></a>
<a href="https://x.com/amirhossein693/status/2131840301811548196"><img src="assets/previews/amirhossein693-548196.gif" width="240" alt="A hovercraft explainer site with demo videos"></a>
<br><a href="https://video.twimg.com/amplify_video/2131839753582518273/vid/avc1/640x360/UbDlL4Ikh4MGfYaL.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/amirhossein693/status/2131840301811548196">A hovercraft explainer site with demo videos</a></b><br>
A 64-second look at a site about hovercraft and how they work, from a five-line prompt, plus vertical and horizontal demo videos.<br>
<sub>一段 64 秒的演示，讲气垫船及其原理的网站，由五行提示做成，并生成竖版和横版演示视频。</sub><br>
<a href="https://x.com/amirhossein693">@amirhossein693</a>
<br><a href="https://x.com/amirhossein693/status/2131840301811548196">Post</a> · <a href="https://video.twimg.com/amplify_video/2131839753582518273/vid/avc1/640x360/UbDlL4Ikh4MGfYaL.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="hamidoai1-383337"></a>
<a href="https://x.com/HamidoAI1/status/2132739224537383337"><img src="assets/previews/hamidoai1-383337.gif" width="240" alt="An interactive 3D hotel-suite tour"></a>
<br><a href="https://video.twimg.com/amplify_video/2132739076021170176/vid/avc1/640x360/U5SuzXfOtsgIhBeX.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/HamidoAI1/status/2132739224537383337">An interactive 3D hotel-suite tour</a></b><br>
An interactive 3D virtual tour interface for a hotel suite, built with GPT 6.3 Astra, with a 3D overview mode instead of static photo galleries.<br>
<sub>用 GPT 6.3 Astra 做的酒店套房 3D 交互式虚拟导览界面，提供 3D 总览模式，替代静态照片墙。</sub><br>
<a href="https://x.com/HamidoAI1">@HamidoAI1</a>
<br><a href="https://x.com/HamidoAI1/status/2132739224537383337">Post</a> · <a href="https://video.twimg.com/amplify_video/2132739076021170176/vid/avc1/640x360/U5SuzXfOtsgIhBeX.mp4">Video</a> · 2026-12-15
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="hamidoai1-384153"></a>
<a href="https://x.com/HamidoAI1/status/2132042244148384153"><img src="assets/previews/hamidoai1-384153.gif" width="240" alt="A luxury real estate hero concept"></a>
<br><a href="https://video.twimg.com/amplify_video/2132042091123322880/vid/avc1/640x360/SQmei--6RJpxLShX.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/HamidoAI1/status/2132042244148384153">A luxury real estate hero concept</a></b><br>
A 20-second hero concept for luxury real estate that the author says was made without a film crew, render farm or front-end sprint.<br>
<sub>一段 20 秒的豪华地产主视觉概念，作者说不需要摄制组、渲染农场或前端开发周期。</sub><br>
<a href="https://x.com/HamidoAI1">@HamidoAI1</a>
<br><a href="https://x.com/HamidoAI1/status/2132042244148384153">Post</a> · <a href="https://video.twimg.com/amplify_video/2132042091123322880/vid/avc1/640x360/SQmei--6RJpxLShX.mp4">Video</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="imax-cinema-280497"></a>
<a href="https://x.com/IMAX_cinema/status/2131909783947280497"><img src="assets/previews/imax-cinema-280497.gif" width="240" alt="A site for exploring an IMAX theatre"></a>
<br><a href="https://video.twimg.com/amplify_video/2131908736780529664/vid/avc1/720x1278/-lxQgJyF9bU-smyF.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/IMAX_cinema/status/2131909783947280497">A site for exploring an IMAX theatre</a></b><br>
A 17-second look at a site for exploring the inside of an IMAX theatre. Demo linked.<br>
<sub>一段 17 秒演示，一个可探索 IMAX 影厅内部的网站，附演示链接。</sub><br>
<a href="https://x.com/IMAX_cinema">@IMAX_cinema</a>
<br><a href="https://x.com/IMAX_cinema/status/2131909783947280497">Post</a> · <a href="https://imax-seat-view-jp.spicyadage9.chatgpt.site/">Demo</a> · <a href="https://video.twimg.com/amplify_video/2131908736780529664/vid/avc1/720x1278/-lxQgJyF9bU-smyF.mp4">Video</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="adishj-212452"></a>
<a href="https://x.com/_adishj/status/2131587424883212452"><img src="assets/previews/adishj-212452.gif" width="240" alt="A visual design test with the Motion harness"></a>
<br><a href="https://video.twimg.com/amplify_video/2131587368947982336/vid/avc1/640x360/nH9n4UQuTDjbeJXP.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/_adishj/status/2131587424883212452">A visual design test with the Motion harness</a></b><br>
A 14-second design from one prompt in the motion_so harness; the author says Astra beat Opus 5.5 on visual design.<br>
<sub>一段 14 秒设计作品，在 motion_so 环境里一句提示生成；作者说 Astra 在视觉设计上超过 Opus 5.5。</sub><br>
<a href="https://x.com/_adishj">@_adishj</a>
<br><a href="https://x.com/_adishj/status/2131587424883212452">Post</a> · <a href="https://video.twimg.com/amplify_video/2131587368947982336/vid/avc1/640x360/nH9n4UQuTDjbeJXP.mp4">Video</a> · 2026-12-12
</td>
</tr>
</table>

[All 86](works/websites-ui.md)

<a id="games"></a>

### Games

Games and other playable pieces. Showing 9 of 361.

<table>
<tr>
<td width="33%" valign="top">
<a id="aftershock-destruction-game"></a>
<a href="https://x.com/mattshumer_/status/2131474253505573013"><img src="assets/previews/aftershock-destruction-game.gif" width="240" alt="A destruction game from one prompt"></a>
<br><a href="https://video.twimg.com/amplify_video/2131474037519921152/vid/avc1/684x360/FxjtgPMHxt0n-V3v.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/mattshumer_/status/2131474253505573013">A destruction game from one prompt</a></b><br>
A browser game where you wreck buildings and watch them come apart. The author says GPT-6.3 Astra made it in one go, and it is playable.<br>
<sub>在浏览器里砸楼、看楼一块块塌下来的小游戏。作者说是 GPT-6.3 Astra 一次做成的，可以直接玩。</sub><br>
<a href="https://x.com/mattshumer_">@mattshumer_</a>
<br><a href="https://x.com/mattshumer_/status/2131474253505573013">Post</a> · <a href="https://www.spawn.co/@mattshumer/aftershock">Demo</a> · <a href="https://video.twimg.com/amplify_video/2131474037519921152/vid/avc1/684x360/FxjtgPMHxt0n-V3v.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="tokengremlin-576035"></a>
<a href="https://x.com/TokenGremlin/status/2131553197080576035"><img src="assets/previews/tokengremlin-576035.gif" width="240" alt="Sunwind, a 3D world in one HTML file"></a>
<br><a href="https://video.twimg.com/amplify_video/2131553070819446785/vid/avc1/640x360/ODMS5XSvWNsUYrhp.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/TokenGremlin/status/2131553197080576035">Sunwind, a 3D world in one HTML file</a></b><br>
Sunwind is a 3D game world shown in a 51-second video; the author says it took 1 hour 11 minutes.<br>
<sub>Sunwind 是一个 3D 游戏世界，视频时长 51 秒；作者说耗时 1 小时 11 分钟。</sub><br>
<a href="https://x.com/TokenGremlin">@TokenGremlin</a>
<br><a href="https://x.com/TokenGremlin/status/2131553197080576035">Post</a> · <a href="https://video.twimg.com/amplify_video/2131553070819446785/vid/avc1/640x360/ODMS5XSvWNsUYrhp.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="slopwater-underwater-game"></a>
<a href="https://x.com/theo/status/2131472985521607127"><img src="assets/previews/slopwater-underwater-game.gif" width="240" alt="Slopwater, an underwater game you can play in the browser"></a>
<br><a href="https://video.twimg.com/amplify_video/2131472570616872960/vid/avc1/640x360/yel86r2P8S4605cI.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/theo/status/2131472985521607127">Slopwater, an underwater game you can play in the browser</a></b><br>
A 3D game about exploring under the sea, made as a step up from the author's earlier “Fishslop” model test. It is live in the browser.<br>
<sub>一个在海底探索的 3D 游戏，作者拿它当自己之前「Fishslop」模型测试的升级版。浏览器里就能玩。</sub><br>
<a href="https://x.com/theo">@theo</a>
<br><a href="https://x.com/theo/status/2131472985521607127">Post</a> · <a href="https://games.tslop.org/slopwater">Demo</a> · <a href="https://video.twimg.com/amplify_video/2131472570616872960/vid/avc1/640x360/yel86r2P8S4605cI.mp4">Video</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="tokengremlin-784256"></a>
<a href="https://x.com/TokenGremlin/status/2131546330287784256"><img src="assets/previews/tokengremlin-784256.gif" width="240" alt="A Three.js browser game with 80 Blender meshes"></a>
<br><a href="https://video.twimg.com/amplify_video/2131546136460537856/vid/avc1/640x360/GrZwaVs7fMhetdZg.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/TokenGremlin/status/2131546330287784256">A Three.js browser game with 80 Blender meshes</a></b><br>
A Three.js browser game whose 80 meshes came from Python scripts run in Blender; the author says it took 50 minutes and 2% of the Pro quota. Demo linked.<br>
<sub>浏览器里的 Three.js 游戏，80 个模型由 Blender 里的 Python 脚本生成；作者说耗时 50 分钟、用掉 Pro 额度 2%，可试玩。</sub><br>
<a href="https://x.com/TokenGremlin">@TokenGremlin</a>
<br><a href="https://x.com/TokenGremlin/status/2131546330287784256">Post</a> · <a href="https://blackrain-last-district-7gz.tokengremlin.chatgpt.site/">Demo</a> · <a href="https://video.twimg.com/amplify_video/2131546136460537856/vid/avc1/640x360/GrZwaVs7fMhetdZg.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="tokengremlin-112460"></a>
<a href="https://x.com/TokenGremlin/status/2132062028676112460"><img src="assets/previews/tokengremlin-112460.gif" width="240" alt="An open-world racing game turned cyberpunk city"></a>
<br><a href="https://video.twimg.com/amplify_video/2132060914308296704/vid/avc1/640x360/Pv3rcppihIISW3Ul.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/TokenGremlin/status/2132062028676112460">An open-world racing game turned cyberpunk city</a></b><br>
A racing game built with Python-generated Blender projects, Three.js and WebGPU; the author says two prompts, 1 hour 2 minutes and 3.6% of the Pro quota.<br>
<sub>用 Blender、Three.js 和 WebGPU 做的赛车游戏；作者说只用两句提示、耗时 1 小时 2 分钟、占 Pro 额度 3.6%。</sub><br>
<a href="https://x.com/TokenGremlin">@TokenGremlin</a>
<br><a href="https://x.com/TokenGremlin/status/2132062028676112460">Post</a> · <a href="https://video.twimg.com/amplify_video/2132060914308296704/vid/avc1/640x360/Pv3rcppihIISW3Ul.mp4">Video</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="linea-gt-racing-game"></a>
<a href="https://x.com/skirano/status/2131468244158726622"><img src="assets/previews/linea-gt-racing-game.gif" width="240" alt="A racing game from one prompt, built over 24 hours"></a>
<br><a href="https://video.twimg.com/amplify_video/2131466621113769984/vid/avc1/640x360/0rZ_SZ2VcSVewmIg.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/skirano/status/2131468244158726622">A racing game from one prompt, built over 24 hours</a></b><br>
A 3D racing game called LINEA GT: a garage, circuits from snow to canyon to a night city, rain, a cockpit camera and pit stops.<br>
<sub>一个叫 LINEA GT 的 3D 赛车游戏：有车库，赛道从雪地、峡谷到夜晚城市，有雨天、驾驶舱视角和进站。</sub><br>
<a href="https://x.com/skirano">@skirano</a>
<br><a href="https://x.com/skirano/status/2131468244158726622">Post</a> · <a href="https://video.twimg.com/amplify_video/2131466621113769984/vid/avc1/640x360/0rZ_SZ2VcSVewmIg.mp4">Video</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="frenchrapus-947186"></a>
<a href="https://x.com/FrenchRapUS/status/2131824202516947186"><img src="assets/previews/frenchrapus-947186.gif" width="240" alt="A realistic futuristic game in the style of GTA"></a>
<br><a href="https://video.twimg.com/amplify_video/2131823855551262720/vid/avc1/650x360/sh1OUinxRyZSC6pt.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/FrenchRapUS/status/2131824202516947186">A realistic futuristic game in the style of GTA</a></b><br>
A realistic video game set in a futuristic city in the spirit of GTA, shown in a 78-second video; the post says it was made in 12 hours with GPT-6.3 Astra.<br>
<sub>一款写实风格、类似未来版 GTA 的游戏，78 秒视频展示。帖子说它用 GPT-6.3 Astra 在 12 小时内做成。</sub><br>
<a href="https://x.com/FrenchRapUS">@FrenchRapUS</a>
<br><a href="https://x.com/FrenchRapUS/status/2131824202516947186">Post</a> · <a href="https://video.twimg.com/amplify_video/2131823855551262720/vid/avc1/650x360/sh1OUinxRyZSC6pt.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="tokengremlin-446770"></a>
<a href="https://x.com/TokenGremlin/status/2131539183445446770"><img src="assets/previews/tokengremlin-446770.gif" width="240" alt="A dark fantasy RPG in Three.js"></a>
<br><a href="https://video.twimg.com/amplify_video/2131538704523042816/vid/avc1/640x360/-7dSGkqg5E9K95Io.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/TokenGremlin/status/2131539183445446770">A dark fantasy RPG in Three.js</a></b><br>
A dark fantasy RPG with a gothic cathedral, flooded courtyards, huge statues and an armored knight in a cape; built in Three.js, some assets in Blender.<br>
<sub>黑暗奇幻 RPG，有哥特大教堂、积水庭院、巨像和披斗篷的铠甲骑士；用 Three.js 做成，部分素材来自 Blender。</sub><br>
<a href="https://x.com/TokenGremlin">@TokenGremlin</a>
<br><a href="https://x.com/TokenGremlin/status/2131539183445446770">Post</a> · <a href="https://video.twimg.com/amplify_video/2131538704523042816/vid/avc1/640x360/-7dSGkqg5E9K95Io.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="akakuma0219-945746"></a>
<a href="https://x.com/akakuma0219/status/2131561938668945746"><img src="assets/previews/akakuma0219-945746.gif" width="240" alt="A pirate-ship cannon battle game in Three.js"></a>
<br><a href="https://video.twimg.com/amplify_video/2131561086994497536/vid/avc1/640x360/xvtwyqoAl0dOnjGy.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/akakuma0219/status/2131561938668945746">A pirate-ship cannon battle game in Three.js</a></b><br>
A Three.js game in which pirate ships trade cannon fire, built from a one-line request; the author says it took 20 minutes, code only, no Blender.<br>
<sub>一款海盗船互相开炮的 Three.js 游戏，来自一句话需求。作者说 20 分钟做成，只用代码，没用 Blender。</sub><br>
<a href="https://x.com/akakuma0219">@akakuma0219</a>
<br><a href="https://x.com/akakuma0219/status/2131561938668945746">Post</a> · <a href="https://video.twimg.com/amplify_video/2131561086994497536/vid/avc1/640x360/xvtwyqoAl0dOnjGy.mp4">Video</a> · 2026-12-12
<details><summary>Prompt</summary><p>海賊船で大砲で撃ち合うゲーム作って</p></details>
</td>
</tr>
</table>

[All 361](works/games.md)

<a id="3d-webgl"></a>

### 3D & WebGL

3D scenes, WebGL, and spatial work. Showing 9 of 564.

<table>
<tr>
<td width="33%" valign="top">
<a id="xikhar-960467"></a>
<a href="https://x.com/xikhar/status/2131710174582960467"><img src="assets/previews/xikhar-960467.gif" width="240" alt="A 12-hour Unreal, fal and Blender preview"></a>
<br><a href="https://video.twimg.com/amplify_video/2131709398519336960/vid/avc1/640x360/Zx8iwlKnhevR83AF.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/xikhar/status/2131710174582960467">A 12-hour Unreal, fal and Blender preview</a></b><br>
An 84-second video built with Unreal Engine, fal and Blender; the author says it took 12 hours of work, and the post doesn't say what it shows.<br>
<sub>一段 84 秒的视频，用 Unreal Engine、fal 和 Blender 做成，作者说花了 12 小时，帖子没说具体内容。</sub><br>
<a href="https://x.com/xikhar">@xikhar</a>
<br><a href="https://x.com/xikhar/status/2131710174582960467">Post</a> · <a href="https://video.twimg.com/amplify_video/2131709398519336960/vid/avc1/640x360/Zx8iwlKnhevR83AF.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="sutro-baths-blender-6-3"></a>
<a href="https://x.com/sharifshameem/status/2131470229683548483"><img src="assets/previews/sutro-baths-blender-6-3.gif" width="240" alt="6.3 Astra recreates the Sutro Baths in Blender"></a>
<br><a href="https://video.twimg.com/amplify_video/2131468268355637248/vid/avc1/640x360/aRFtmhIV9ueNHDaq.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/sharifshameem/status/2131470229683548483">6.3 Astra recreates the Sutro Baths in Blender</a></b><br>
San Francisco's Sutro Baths, destroyed by fire in 1966, rebuilt as a Blender scene and shown in a 60-second 4K flythrough.<br>
<sub>1966 年毁于大火的旧金山苏特罗浴场，在 Blender 里重新搭起来，做成一支 60 秒的 4K 漫游镜头。</sub><br>
<a href="https://x.com/sharifshameem">@sharifshameem</a>
<br><a href="https://x.com/sharifshameem/status/2131470229683548483">Post</a> · <a href="https://video.twimg.com/amplify_video/2131468268355637248/vid/avc1/640x360/aRFtmhIV9ueNHDaq.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="dimillian-361417"></a>
<a href="https://x.com/Dimillian/status/2131676819099361417"><img src="assets/previews/dimillian-361417.gif" width="240" alt="Afterlight, a global illumination demo in the browser"></a>
<br><a href="https://video.twimg.com/amplify_video/2131676259318939648/vid/avc1/640x360/st7AU-Tz7Phug9HC.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/Dimillian/status/2131676819099361417">Afterlight, a global illumination demo in the browser</a></b><br>
A real-time global illumination demo you can open in a web browser; the author says it started as a clean-room global illumination build.<br>
<sub>一个能在浏览器里直接打开的实时全局光照演示，作者说它最初是一个从零写起的全局光照项目。</sub><br>
<a href="https://x.com/Dimillian">@Dimillian</a>
<br><a href="https://x.com/Dimillian/status/2131676819099361417">Post</a> · <a href="https://video.twimg.com/amplify_video/2131676259318939648/vid/avc1/640x360/st7AU-Tz7Phug9HC.mp4">Video</a> · 2026-12-12
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="norio-871262"></a>
<a href="https://x.com/norio/status/2131707015533871262"><img src="assets/previews/norio-871262.gif" width="240" alt="A Tokyo station platform in Three.js"></a>
<br><a href="https://video.twimg.com/amplify_video/2131705034618687488/vid/avc1/640x360/wix6EUPbb0M8ek09.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/norio/status/2131707015533871262">A Tokyo station platform in Three.js</a></b><br>
A Three.js scene of a Tokyo station platform; the author says Astra on max made it from the first instruction in under 40 minutes, video included.<br>
<sub>用 Three.js 搭出的东京车站月台场景。作者说开 max 档、第一条指令下去不到 40 分钟就一次做成，连演示视频都备好了。</sub><br>
<a href="https://x.com/norio">@norio</a>
<br><a href="https://x.com/norio/status/2131707015533871262">Post</a> · <a href="https://video.twimg.com/amplify_video/2131705034618687488/vid/avc1/640x360/wix6EUPbb0M8ek09.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="adrianabelarde-414464"></a>
<a href="https://x.com/adrianabelarde/status/2131606865507414464"><img src="assets/previews/adrianabelarde-414464.gif" width="240" alt="Garden House, a floor plan that opens into a 3D house"></a>
<br><a href="https://video.twimg.com/amplify_video/2131606757634183168/vid/avc1/706x360/PGR7BfO7i5PPTya_.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/adrianabelarde/status/2131606865507414464">Garden House, a floor plan that opens into a 3D house</a></b><br>
A 42-second demo in which the flat floor plan of the Garden House unfolds into a three-dimensional house; the author says it was made in one shot.<br>
<sub>一段 42 秒的演示：Garden House 的平面户型图展开成一栋立体房屋。作者说是一次做成的。</sub><br>
<a href="https://x.com/adrianabelarde">@adrianabelarde</a>
<br><a href="https://x.com/adrianabelarde/status/2131606865507414464">Post</a> · <a href="https://video.twimg.com/amplify_video/2131606757634183168/vid/avc1/706x360/PGR7BfO7i5PPTya_.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="krishnerkar-347304"></a>
<a href="https://x.com/krishnerkar/status/2131877531280347304"><img src="assets/previews/krishnerkar-347304.gif" width="240" alt="Sagrada Família's 144-year construction as a timelapse"></a>
<br><a href="https://video.twimg.com/amplify_video/2131872402816765952/vid/avc1/640x360/7lprvWJzZKUgNf94.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/krishnerkar/status/2131877531280347304">Sagrada Família's 144-year construction as a timelapse</a></b><br>
A 2-minute Blender timelapse of the Sagrada Família going up over 144 years; the author says one prompt led to a 20-hour run gathering archives and blueprints.<br>
<sub>在 Blender 里建模的 2 分钟延时影像，重现圣家堂 144 年的建造。作者说只给了一个提示词，模型跑了 20 小时搜集档案和图纸。</sub><br>
<a href="https://x.com/krishnerkar">@krishnerkar</a>
<br><a href="https://x.com/krishnerkar/status/2131877531280347304">Post</a> · <a href="https://video.twimg.com/amplify_video/2131872402816765952/vid/avc1/640x360/7lprvWJzZKUgNf94.mp4">Video</a> · 2026-12-12
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="kevin-t-ngo-820360"></a>
<a href="https://x.com/kevin_t_ngo/status/2132139799821820360"><img src="assets/previews/kevin-t-ngo-820360.gif" width="240" alt="A scene built with Unreal, Blender and fal in 18 hours"></a>
<br><a href="https://video.twimg.com/amplify_video/2132138580537692160/vid/avc1/640x360/8YsPTId7RDwMEL7d.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/kevin_t_ngo/status/2132139799821820360">A scene built with Unreal, Blender and fal in 18 hours</a></b><br>
A 130-second piece made with Unreal Engine, Blender and fal; the author says it took 18 hours.<br>
<sub>一段 130 秒的作品，用 Unreal Engine、Blender 和 fal 制作，作者说花了 18 小时。</sub><br>
<a href="https://x.com/kevin_t_ngo">@kevin_t_ngo</a>
<br><a href="https://x.com/kevin_t_ngo/status/2132139799821820360">Post</a> · <a href="https://video.twimg.com/amplify_video/2132138580537692160/vid/avc1/640x360/8YsPTId7RDwMEL7d.mp4">Video</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="khazix0918-996911"></a>
<a href="https://x.com/Khazix0918/status/2131535183144996911"><img src="assets/previews/khazix0918-996911.gif" width="240" alt="The world of *Along the River During the Qingming Festival*"></a>
<br><a href="https://video.twimg.com/amplify_video/2131534807645696000/vid/avc1/640x360/Rq9LDSY36Wfo512H.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/Khazix0918/status/2131535183144996911">The world of *Along the River During the Qingming Festival*</a></b><br>
The scroll painting Along the River During the Qingming Festival turned into a world of its own, shown in a 60-second video; the author says Astra took 3 hours.<br>
<sub>把名画《清明上河图》做成一个完整的世界，用 60 秒视频展示，作者说 GPT-6.3 Astra 花了 3 小时。</sub><br>
<a href="https://x.com/Khazix0918">@Khazix0918</a>
<br><a href="https://x.com/Khazix0918/status/2131535183144996911">Post</a> · <a href="https://video.twimg.com/amplify_video/2131534807645696000/vid/avc1/640x360/Rq9LDSY36Wfo512H.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="studio-yebisu-597259"></a>
<a href="https://x.com/studio_yebisu/status/2131579293029597259"><img src="assets/previews/studio-yebisu-597259.gif" width="240" alt="A 19-shot film rendered in C++"></a>
<br><a href="https://video.twimg.com/amplify_video/2131579184141185025/vid/avc1/720x360/eE6gW9Su0-00UraI.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/studio_yebisu/status/2131579293029597259">A 19-shot film rendered in C++</a></b><br>
A 60-second film of 19 cuts and about 32.4M polygons, written in C++ with no live footage; the author says it took about 1 hour 7 minutes.<br>
<sub>一支 60 秒、19 个镜头、约 3240 万个多边形的短片，全部用 C++ 写成，没有实拍素材，作者说用时约 1 小时 7 分钟。</sub><br>
<a href="https://x.com/studio_yebisu">@studio_yebisu</a>
<br><a href="https://x.com/studio_yebisu/status/2131579293029597259">Post</a> · <a href="https://video.twimg.com/amplify_video/2131579184141185025/vid/avc1/720x360/eE6gW9Su0-00UraI.mp4">Video</a> · 2026-12-12
</td>
</tr>
</table>

[All 564](works/3d-webgl.md)

<a id="animation-video"></a>

### Animation & Video

Animation, video, and pieces with sound. Showing 9 of 920.

<table>
<tr>
<td width="33%" valign="top">
<a id="elizaveta-ai-118479"></a>
<a href="https://x.com/Elizaveta_ai/status/2131841074440118479"><img src="assets/previews/elizaveta-ai-118479.gif" width="240" alt="A dog that disappears when you pause"></a>
<br><a href="https://video.twimg.com/amplify_video/2131841008300101632/vid/avc1/784x720/96UIPPHUxxjMDpry.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/Elizaveta_ai/status/2131841074440118479">A dog that disappears when you pause</a></b><br>
A 14-second take on a viral optical illusion: a dog that seems to vanish the moment you pause the video. The author credits GPT-6.3 Astra.<br>
<sub>一段 14 秒的短片，复刻一个走红的视觉错觉：视频一暂停，画面里的狗就不见了。作者说是 GPT-6.3 Astra 做的。</sub><br>
<a href="https://x.com/Elizaveta_ai">@Elizaveta_ai</a>
<br><a href="https://x.com/Elizaveta_ai/status/2131841074440118479">Post</a> · <a href="https://video.twimg.com/amplify_video/2131841008300101632/vid/avc1/784x720/96UIPPHUxxjMDpry.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="goal-breakdown-explainer-6-3"></a>
<a href="https://x.com/TheMoustafa_/status/2131471102853722370"><img src="assets/previews/goal-breakdown-explainer-6-3.gif" width="240" alt="A goal, broken down with arrows and a voiceover"></a>
<br><a href="https://video.twimg.com/amplify_video/2131468514510901248/vid/avc1/720x360/6vRWteXJkoBUMVjq.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/TheMoustafa_/status/2131471102853722370">A goal, broken down with arrows and a voiceover</a></b><br>
The author gave the model a clip of a goal and asked where the defence went wrong. It graded each player and returned a 90-second explainer with arrows, player highlights, a voice…<br>
<sub>作者给模型一段进球视频，问防守哪里出了错。模型给每个球员打分，交回一支 90 秒的解说片，有箭头、球员高亮、配音和钢琴配乐。</sub><br>
<a href="https://x.com/TheMoustafa_">@TheMoustafa_</a>
<br><a href="https://x.com/TheMoustafa_/status/2131471102853722370">Post</a> · <a href="https://video.twimg.com/amplify_video/2131468514510901248/vid/avc1/720x360/6vRWteXJkoBUMVjq.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="little-wing-guitar-lesson"></a>
<a href="https://x.com/gakonst/status/2131513729556815971"><img src="assets/previews/little-wing-guitar-lesson.gif" width="240" alt="A live recording turned into a note-by-note guitar lesson"></a>
<br><a href="https://video.twimg.com/amplify_video/2131513622597890048/vid/avc1/640x360/8vyZSSEcZHVEp471.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/gakonst/status/2131513729556815971">A live recording turned into a note-by-note guitar lesson</a></b><br>
The author asked for a lesson on Jimi Hendrix's “Little Wing” from a 1969 live show, with annotations on the video synced to a fretboard and tab. The result is a 4.6-minute lesson.<br>
<sub>作者让模型拿 Jimi Hendrix 1969 年现场演出的《Little Wing》做一节课：在画面上标注，同时配上同步的指板和六线谱。成品是一支 4 分半的教学视频。</sub><br>
<a href="https://x.com/gakonst">@gakonst</a>
<br><a href="https://x.com/gakonst/status/2131513729556815971">Post</a> · <a href="https://video.twimg.com/amplify_video/2131513622597890048/vid/avc1/640x360/8vyZSSEcZHVEp471.mp4">Video</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="most-ai-slop-video-6-3"></a>
<a href="https://x.com/MatthewBerman/status/2131483662709592168"><img src="assets/previews/most-ai-slop-video-6-3.gif" width="240" alt="“Make the most AI-slop video you possibly can”"></a>
<br><a href="https://video.twimg.com/amplify_video/2131483325835694080/vid/avc1/720x1280/nQJJF35-jk5i0Rf3.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/MatthewBerman/status/2131483662709592168">“Make the most AI-slop video you possibly can”</a></b><br>
A 60-second vertical video from a one-line prompt, posted without changes. How it was rendered is not stated.<br>
<sub>一句提示词做出的 60 秒竖屏视频，作者说没有改动。用什么渲染的，作者没说。</sub><br>
<a href="https://x.com/MatthewBerman">@MatthewBerman</a>
<br><a href="https://x.com/MatthewBerman/status/2131483662709592168">Post</a> · <a href="https://video.twimg.com/amplify_video/2131483325835694080/vid/avc1/720x1280/nQJJF35-jk5i0Rf3.mp4">Video</a> · 2026-12-11
<details><summary>Prompt</summary><p>Make the most AI-slop video you possibly can</p></details>
</td>
<td width="33%" valign="top">
<a id="mnat-750305"></a>
<a href="https://x.com/_mnat_/status/2131543256177750305"><img src="assets/previews/mnat-750305.gif" width="240" alt="Daft Punk's One More Time, rebuilt from samples"></a>
<br><a href="https://video.twimg.com/amplify_video/2131542619528556545/vid/avc1/720x900/p52HK1D7ziTnwrJC.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/_mnat_/status/2131543256177750305">Daft Punk's One More Time, rebuilt from samples</a></b><br>
A 78-second video recreating One More Time from samples the model found online, which the author takes as proof of its audio and visual understanding.<br>
<sub>一段 78 秒的视频，用模型在网上找到的采样重建《One More Time》，作者认为这说明它能理解声音和画面。</sub><br>
<a href="https://x.com/_mnat_">@_mnat_</a>
<br><a href="https://x.com/_mnat_/status/2131543256177750305">Post</a> · <a href="https://video.twimg.com/amplify_video/2131542619528556545/vid/avc1/720x900/p52HK1D7ziTnwrJC.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="crystal-palace-blender-6-3"></a>
<a href="https://x.com/Dimillian/status/2131468152685121921"><img src="assets/previews/crystal-palace-blender-6-3.gif" width="240" alt="6.3 Astra rebuilds the Crystal Palace in Blender"></a>
<br><a href="https://video.twimg.com/amplify_video/2131286426536792064/vid/avc1/644x270/wviBWIp9O9u3rSGx.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/Dimillian/status/2131468152685121921">6.3 Astra rebuilds the Crystal Palace in Blender</a></b><br>
London's Crystal Palace, destroyed by fire in 1936, rebuilt by the model as a Blender scene and shown in a 60-second 4K film.<br>
<sub>1936 年被大火烧毁的伦敦水晶宫，由模型在 Blender 里重新搭起来，做成一支 60 秒的 4K 片子。</sub><br>
<a href="https://x.com/Dimillian">@Dimillian</a>
<br><a href="https://x.com/Dimillian/status/2131468152685121921">Post</a> · <a href="https://video.twimg.com/amplify_video/2131286426536792064/vid/avc1/644x270/wviBWIp9O9u3rSGx.mp4">Video</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="soranoumihime-942634"></a>
<a href="https://x.com/soranoumihime/status/2132034422165942634"><img src="assets/previews/soranoumihime-942634.gif" width="240" alt="A remake of a well-known Dialyn animation"></a>
<br><a href="https://video.twimg.com/amplify_video/2132033642696478720/vid/avc1/640x270/rirUX9ogs6Bn9v_Q.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/soranoumihime/status/2132034422165942634">A remake of a well-known Dialyn animation</a></b><br>
A 9-second remake of a famous animation by Dialyn, which the author says the model rebuilt from scratch.<br>
<sub>一段 9 秒的动画，复刻 Dialyn 一段有名的作品，作者说是模型从零做出来的。</sub><br>
<a href="https://x.com/soranoumihime">@soranoumihime</a>
<br><a href="https://x.com/soranoumihime/status/2132034422165942634">Post</a> · <a href="https://video.twimg.com/amplify_video/2132033642696478720/vid/avc1/640x270/rirUX9ogs6Bn9v_Q.mp4">Video</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="mnat-258138"></a>
<a href="https://x.com/_mnat_/status/2131961432640258138"><img src="assets/previews/mnat-258138.gif" width="240" alt="The &quot;Beat It&quot; guitar solo, simulated in the browser"></a>
<br><a href="https://video.twimg.com/amplify_video/2131960696363765760/vid/avc1/426x360/K7qV6R_ZFM3g6qYk.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/_mnat_/status/2131961432640258138">The &quot;Beat It&quot; guitar solo, simulated in the browser</a></b><br>
A real-time browser simulation of Eddie Van Halen's Beat It solo, played as his fingers played it; the author says Astra derived the tone from the studio take.<br>
<sub>在浏览器里实时物理模拟迈克尔·杰克逊《Beat It》的吉他独奏，按 Eddie 的指法弹出。作者说音色是 Astra 从录音室版本反推的。</sub><br>
<a href="https://x.com/_mnat_">@_mnat_</a>
<br><a href="https://x.com/_mnat_/status/2131961432640258138">Post</a> · <a href="https://video.twimg.com/amplify_video/2131960696363765760/vid/avc1/426x360/K7qV6R_ZFM3g6qYk.mp4">Video</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="nostroah-603208"></a>
<a href="https://x.com/Nostroah/status/2131796004521603208"><img src="assets/previews/nostroah-603208.gif" width="240" alt="A video breakdown of one of the author's favorite songs"></a>
<br><a href="https://video.twimg.com/amplify_video/2131795437103329280/vid/avc1/720x900/Brwu9pKJXYCaeuJr.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/Nostroah/status/2131796004521603208">A video breakdown of one of the author's favorite songs</a></b><br>
A video of about 2 minutes 16 seconds that breaks down one of the author's favorite songs; the author says it came out on the first try. The song isn't named.<br>
<sub>一段约 2 分 16 秒的视频，拆解作者最喜欢的一首歌，作者说第一次就做成了，帖子没说是哪首歌。</sub><br>
<a href="https://x.com/Nostroah">@Nostroah</a>
<br><a href="https://x.com/Nostroah/status/2131796004521603208">Post</a> · <a href="https://video.twimg.com/amplify_video/2131795437103329280/vid/avc1/720x900/Brwu9pKJXYCaeuJr.mp4">Video</a> · 2026-12-12
</td>
</tr>
</table>

[All 920](works/animation-video.md)

<a id="dataviz"></a>

### Data viz

Data visualization. Showing 9 of 12.

<table>
<tr>
<td width="33%" valign="top">
<a id="ashebytes-335490"></a>
<a href="https://x.com/ashebytes/status/2131582293676335490"><img src="assets/previews/ashebytes-335490.gif" width="240" alt="A digital wardrobe visualized from receipts and Instagram"></a>
<br><a href="https://video.twimg.com/amplify_video/2131581846810959872/vid/avc1/640x360/1UwhMUDfnUPlRX7D.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/ashebytes/status/2131582293676335490">A digital wardrobe visualized from receipts and Instagram</a></b><br>
A 40-second visualization of the author's wardrobe from Gmail receipts and Instagram, which the author says came from one shot.<br>
<sub>一段 40 秒的可视化，用 Gmail 收据和 Instagram 把作者的衣橱整理出来，作者说一次生成。</sub><br>
<a href="https://x.com/ashebytes">@ashebytes</a>
<br><a href="https://x.com/ashebytes/status/2131582293676335490">Post</a> · <a href="https://video.twimg.com/amplify_video/2131581846810959872/vid/avc1/640x360/1UwhMUDfnUPlRX7D.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="danicrack18-752228"></a>
<a href="https://x.com/danicrack18_/status/2131887221187752228"><img src="assets/previews/danicrack18-752228.gif" width="240" alt="A match tracking system with a tactical map"></a>
<br><a href="https://video.twimg.com/amplify_video/2131883571929300992/vid/avc1/640x360/AanwM7nX9ebMPdRC.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/danicrack18_/status/2131887221187752228">A match tracking system with a tactical map</a></b><br>
A 15-second look at a system being built to track every play: players, a synced tactical map, ball trajectory and a frame-by-frame analysis view.<br>
<sub>一段 15 秒演示，作者在做的比赛追踪系统：追踪每名球员、同步战术地图、球轨迹，并可逐帧分析。</sub><br>
<a href="https://x.com/danicrack18_">@danicrack18_</a>
<br><a href="https://x.com/danicrack18_/status/2131887221187752228">Post</a> · <a href="https://video.twimg.com/amplify_video/2131883571929300992/vid/avc1/640x360/AanwM7nX9ebMPdRC.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="tualatrix-750054"></a>
<a href="https://x.com/tualatrix/status/2132657241379750054"><img src="assets/previews/tualatrix-750054.gif" width="240" alt="An interactive explainer of the PopJSON library"></a>
<br><a href="https://video.twimg.com/amplify_video/2132657160073228289/vid/avc1/720x1558/DEMF_Ip5AG7rSy4t.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/tualatrix/status/2132657241379750054">An interactive explainer of the PopJSON library</a></b><br>
An interactive web page made by GPT-6.3 Astra that explains how the Swift JSON library PopJSON differs from swift-yyjson.<br>
<sub>GPT-6.3 Astra 做的交互式网页，讲解 Swift JSON 库 PopJSON 和 swift-yyjson 的区别。</sub><br>
<a href="https://x.com/tualatrix">@tualatrix</a>
<br><a href="https://x.com/tualatrix/status/2132657241379750054">Post</a> · <a href="https://tutu-studio.github.io/PopJSON">Demo</a> · <a href="https://video.twimg.com/amplify_video/2132657160073228289/vid/avc1/720x1558/DEMF_Ip5AG7rSy4t.mp4">Video</a> · 2026-12-15
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="antcaveclub-367301"></a>
<a href="https://x.com/AntCaveClub/status/2131594432877367301"><img src="assets/previews/antcaveclub-367301.gif" width="240" alt="A three-month BTC outlook from one chart"></a>
<br><a href="https://video.twimg.com/amplify_video/2131590459629940736/vid/avc1/640x360/546KCInqI2shyj4x.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/AntCaveClub/status/2131594432877367301">A three-month BTC outlook from one chart</a></b><br>
Given only one BTC chart and no extra data, the model projected the price over the next three months; the clip is 75 seconds.<br>
<sub>只给了一张比特币图、没补充数据，模型推演了未来三个月的价格走势；视频 75 秒。</sub><br>
<a href="https://x.com/AntCaveClub">@AntCaveClub</a>
<br><a href="https://x.com/AntCaveClub/status/2131594432877367301">Post</a> · <a href="https://video.twimg.com/amplify_video/2131590459629940736/vid/avc1/640x360/546KCInqI2shyj4x.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="cactiium-804518"></a>
<a href="https://x.com/cactiium/status/2132492145839804518"><img src="assets/previews/cactiium-804518.gif" width="240" alt="An interactive explainer of zkTLS"></a>
<br><a href="https://video.twimg.com/amplify_video/2132484498629505024/vid/avc1/638x360/7Xv88OabHCPsCrY6.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/cactiium/status/2132492145839804518">An interactive explainer of zkTLS</a></b><br>
An interactive explainer of how zkTLS works, built with GPT-6.3 Astra, where you can switch between MPC and Proxy modes and run a sample proof of funds.<br>
<sub>用 GPT-6.3 Astra 做的 zkTLS 原理交互式讲解，可以在 MPC 和 Proxy 模式间切换，并运行示例资金证明。</sub><br>
<a href="https://x.com/cactiium">@cactiium</a>
<br><a href="https://x.com/cactiium/status/2132492145839804518">Post</a> · <a href="https://video.twimg.com/amplify_video/2132484498629505024/vid/avc1/638x360/7Xv88OabHCPsCrY6.mp4">Video</a> · 2026-12-14
</td>
<td width="33%" valign="top">
<a id="sadalbert10-040660"></a>
<a href="https://x.com/SadAlbert10/status/2131489734124040660"><img src="assets/previews/sadalbert10-040660.gif" width="240" alt="A persistent-mode animation"></a>
<br><a href="https://video.twimg.com/amplify_video/2131489572886585345/vid/avc1/584x270/uS4nKiguehhkcqjT.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/SadAlbert10/status/2131489734124040660">A persistent-mode animation</a></b><br>
A 14-second animation the author calls a persistent-mode animation; the post doesn't say more about what it shows.<br>
<sub>一段 14 秒的动画，作者称之为 persistent 模式动画，帖子没再说具体内容。</sub><br>
<a href="https://x.com/SadAlbert10">@SadAlbert10</a>
<br><a href="https://x.com/SadAlbert10/status/2131489734124040660">Post</a> · <a href="https://video.twimg.com/amplify_video/2131489572886585345/vid/avc1/584x270/uS4nKiguehhkcqjT.mp4">Video</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="bil0090-126659"></a>
<a href="https://x.com/bil0090/status/2131852766486126659"><img src="assets/previews/bil0090-126659.gif" width="240" alt="A timeline of AI progress across labs"></a>
<br><a href="https://video.twimg.com/amplify_video/2131852475908943872/vid/avc1/640x360/7hdPknKvMjb111Bp.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/bil0090/status/2131852766486126659">A timeline of AI progress across labs</a></b><br>
A nearly three-minute timeline comparing how AI looked at the start of the year with now, across labs and models.<br>
<sub>一段近三分钟的时间线，对比年初与现在各家实验室、各个模型的 AI 水平。</sub><br>
<a href="https://x.com/bil0090">@bil0090</a>
<br><a href="https://x.com/bil0090/status/2131852766486126659">Post</a> · <a href="https://video.twimg.com/amplify_video/2131852475908943872/vid/avc1/640x360/7hdPknKvMjb111Bp.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="nodelay-743682"></a>
<a href="https://x.com/_nodelay/status/2131758916178743682"><img src="assets/previews/nodelay-743682.gif" width="240" alt="An issue tracker visualization built on Astra Max"></a>
<br><a href="https://video.twimg.com/amplify_video/2131758776730685440/vid/avc1/640x360/cF1gmIzhGGIPzMFM.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/_nodelay/status/2131758916178743682">An issue tracker visualization built on Astra Max</a></b><br>
A 59-second visualization of an issue tracker, which the author says was built with Astra on the Max setting.<br>
<sub>一段 59 秒的议题追踪（issue tracker）可视化，作者说用 Astra Max 档做成。</sub><br>
<a href="https://x.com/_nodelay">@_nodelay</a>
<br><a href="https://x.com/_nodelay/status/2131758916178743682">Post</a> · <a href="https://video.twimg.com/amplify_video/2131758776730685440/vid/avc1/640x360/cF1gmIzhGGIPzMFM.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="rvm0n-453979"></a>
<a href="https://x.com/rvm0n_/status/2131885467742453979"><img src="assets/previews/rvm0n-453979.gif" width="240" alt="A sheet music visualization"></a>
<br><a href="https://video.twimg.com/amplify_video/2131883250029064194/vid/avc1/720x1280/TgmQPqaJNuJcox7e.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/rvm0n_/status/2131885467742453979">A sheet music visualization</a></b><br>
A 65-second sheet music visualization made with GPT-6.3 Astra; the post gives no other detail.<br>
<sub>一段 65 秒的乐谱可视化，用 GPT-6.3 Astra 制作，帖子没有其他说明。</sub><br>
<a href="https://x.com/rvm0n_">@rvm0n_</a>
<br><a href="https://x.com/rvm0n_/status/2131885467742453979">Post</a> · <a href="https://video.twimg.com/amplify_video/2131883250029064194/vid/avc1/720x1280/TgmQPqaJNuJcox7e.mp4">Video</a> · 2026-12-12
</td>
</tr>
</table>

[All 12](works/dataviz.md)

<a id="agents-automation"></a>

### Agents & Automation

Agents and automation. Showing 9 of 99.

<table>
<tr>
<td width="33%" valign="top">
<a id="josegarciaor-322548"></a>
<a href="https://x.com/josegarciaor/status/2132056423597322548"><img src="assets/previews/josegarciaor-322548.gif" width="240" alt="Detecting motion from wifi signals with ESP32 boards"></a>
<br><a href="https://video.twimg.com/amplify_video/2132055493120004096/vid/avc1/640x360/SOFPtee_wPqYIaaT.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/josegarciaor/status/2132056423597322548">Detecting motion from wifi signals with ESP32 boards</a></b><br>
A 16-second test of whether several home ESP32 boards could detect movement from wifi waves, with no camera or other sensors.<br>
<sub>一段 16 秒测试，用家里几块 ESP32 通过 wifi 信号检测移动，没有摄像头或其他传感器。</sub><br>
<a href="https://x.com/josegarciaor">@josegarciaor</a>
<br><a href="https://x.com/josegarciaor/status/2132056423597322548">Post</a> · <a href="https://video.twimg.com/amplify_video/2132055493120004096/vid/avc1/640x360/SOFPtee_wPqYIaaT.mp4">Video</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="damianonotes-505022"></a>
<a href="https://x.com/DamianoNotes/status/2131809442039505022"><img src="assets/previews/damianonotes-505022.gif" width="240" alt="A playbook for automating long-form YouTube videos"></a>
<br><a href="https://video.twimg.com/amplify_video/2131809288569921536/vid/avc1/640x360/Ehs-fJNQrq1xtZWb.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/DamianoNotes/status/2131809442039505022">A playbook for automating long-form YouTube videos</a></b><br>
A 72-second video the author says was ideated and made entirely by the model with no references, plus a playbook of skills and prompts. Demo linked.<br>
<sub>一段 72 秒的视频，作者说从构思到制作全由模型完成、没有参考，并附上相关技能和提示词的流程，带演示链接。</sub><br>
<a href="https://x.com/DamianoNotes">@DamianoNotes</a>
<br><a href="https://x.com/DamianoNotes/status/2131809442039505022">Post</a> · <a href="https://damkit.pages.dev/">Demo</a> · <a href="https://video.twimg.com/amplify_video/2131809288569921536/vid/avc1/640x360/Ehs-fJNQrq1xtZWb.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="adamdotnew-581998"></a>
<a href="https://x.com/adamdotnew/status/2131552297465581998"><img src="assets/previews/adamdotnew-581998.gif" width="240" alt="A physical engineering claim with a short clip"></a>
<br><a href="https://video.twimg.com/amplify_video/2131550707866275840/vid/avc1/560x360/64IBxOR8EW7AuaAy.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/adamdotnew/status/2131552297465581998">A physical engineering claim with a short clip</a></b><br>
A 17-second clip with the author's claim that GPT-6.3 Astra leads at physical engineering; the post doesn't say what the clip shows.<br>
<sub>一段 17 秒的视频，作者称 GPT-6.3 Astra 在物理工程上最强；帖子没说视频内容。</sub><br>
<a href="https://x.com/adamdotnew">@adamdotnew</a>
<br><a href="https://x.com/adamdotnew/status/2131552297465581998">Post</a> · <a href="https://video.twimg.com/amplify_video/2131550707866275840/vid/avc1/560x360/64IBxOR8EW7AuaAy.mp4">Video</a> · 2026-12-12
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="hansonw-654816"></a>
<a href="https://x.com/_hansonw/status/2131932917278654816"><img src="assets/previews/hansonw-654816.gif" width="240" alt="Working out how far to lower the blinds"></a>
<br><a href="https://video.twimg.com/amplify_video/2131931866307670016/vid/avc1/720x720/pVmuS5eHItKJjojT.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/_hansonw/status/2131932917278654816">Working out how far to lower the blinds</a></b><br>
A 17-second demo in which the model is given an address, a LiDAR scan of a room and seven photos to work out how far to lower the blinds.<br>
<sub>一段 17 秒演示，给模型一个地址、房间的 LiDAR 扫描和七张照片，让它算出百叶窗该放下多少。</sub><br>
<a href="https://x.com/_hansonw">@_hansonw</a>
<br><a href="https://x.com/_hansonw/status/2131932917278654816">Post</a> · <a href="https://video.twimg.com/amplify_video/2131931866307670016/vid/avc1/720x720/pVmuS5eHItKJjojT.mp4">Video</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="forwardeditor-427584"></a>
<a href="https://x.com/ForwardEditor/status/2131506886113427584"><img src="assets/previews/forwardeditor-427584.gif" width="240" alt="The model editing in DaVinci Resolve via MCP"></a>
<br><a href="https://video.twimg.com/amplify_video/2131506281412210688/vid/avc1/640x360/I9vP-t08tM1qCHAk.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/ForwardEditor/status/2131506886113427584">The model editing in DaVinci Resolve via MCP</a></b><br>
A 44-second demo of the model working inside DaVinci Resolve through MCP.<br>
<sub>一段 44 秒演示，模型通过 MCP 在 DaVinci Resolve 中操作。</sub><br>
<a href="https://x.com/ForwardEditor">@ForwardEditor</a>
<br><a href="https://x.com/ForwardEditor/status/2131506886113427584">Post</a> · <a href="https://video.twimg.com/amplify_video/2131506281412210688/vid/avc1/640x360/I9vP-t08tM1qCHAk.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="he-ta-033167"></a>
<a href="https://x.com/he__ta/status/2131735951580033167"><img src="assets/previews/he-ta-033167.gif" width="240" alt="A Persistent-mode result from a three-line prompt"></a>
<br><a href="https://video.twimg.com/amplify_video/2131735570334502912/vid/avc1/640x360/Meu2_5flD2qQxefs.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/he__ta/status/2131735951580033167">A Persistent-mode result from a three-line prompt</a></b><br>
A 57-second result; the author says Persistent mode, one shot, and a prompt of only three lines. The post doesn't say what it is.<br>
<sub>一段 57 秒的成果；作者说是 Persistent 模式一次生成，提示只有三行，帖子没说具体内容。</sub><br>
<a href="https://x.com/he__ta">@he__ta</a>
<br><a href="https://x.com/he__ta/status/2131735951580033167">Post</a> · <a href="https://video.twimg.com/amplify_video/2131735570334502912/vid/avc1/640x360/Meu2_5flD2qQxefs.mp4">Video</a> · 2026-12-12
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="eback-4u-365748"></a>
<a href="https://x.com/eback_4u/status/2131640071124365748"><img src="assets/previews/eback-4u-365748.gif" width="240" alt="DaVinci Resolve driven through MCP"></a>
<br><a href="https://video.twimg.com/amplify_video/2131639715715760128/vid/avc1/640x360/zHYDpxVv5q4L3O7C.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/eback_4u/status/2131640071124365748">DaVinci Resolve driven through MCP</a></b><br>
A 30-second demo in which the model operates DaVinci Resolve itself through MCP.<br>
<sub>一段 30 秒演示，模型通过 MCP 自己操作 DaVinci Resolve。</sub><br>
<a href="https://x.com/eback_4u">@eback_4u</a>
<br><a href="https://x.com/eback_4u/status/2131640071124365748">Post</a> · <a href="https://video.twimg.com/amplify_video/2131639715715760128/vid/avc1/640x360/zHYDpxVv5q4L3O7C.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="finnardley-560600"></a>
<a href="https://x.com/finnardley/status/2131856696058560600"><img src="assets/previews/finnardley-560600.gif" width="240" alt="A 3D map channel recreated from one prompt"></a>
<br><a href="https://video.twimg.com/amplify_video/2131854536306200576/vid/avc1/720x1280/_SvIxL-lJX0eEow3.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/finnardley/status/2131856696058560600">A 3D map channel recreated from one prompt</a></b><br>
A 61-second recreation of a large 3D map video channel; the author says one prompt and $0 on video generation, with a free workflow and skill. Demo linked.<br>
<sub>一段 61 秒视频，复刻某个大型 3D 地图频道；作者说一句提示、视频生成花费 0 美元，并附免费工作流和技能，带演示链接。</sub><br>
<a href="https://x.com/finnardley">@finnardley</a>
<br><a href="https://x.com/finnardley/status/2131856696058560600">Post</a> · <a href="https://finnardley.com/kitss">Demo</a> · <a href="https://video.twimg.com/amplify_video/2131854536306200576/vid/avc1/720x1280/_SvIxL-lJX0eEow3.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="dken-w-819306"></a>
<a href="https://x.com/dken_w/status/2131810298994819306"><img src="assets/previews/dken-w-819306.gif" width="240" alt="A three-hour Persistent-mode run from a similar prompt"></a>
<br><a href="https://video.twimg.com/amplify_video/2131810188583944192/vid/avc1/640x360/voCbRNZLcqLr1rdJ.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/dken_w/status/2131810298994819306">A three-hour Persistent-mode run from a similar prompt</a></b><br>
A 34-second result from Persistent mode; the author says it ran about 3 hours from a prompt like another post's, in one shot.<br>
<sub>一段 34 秒的 Persistent 模式成果；作者说用类似另一帖的提示词跑了约 3 小时，一次生成。</sub><br>
<a href="https://x.com/dken_w">@dken_w</a>
<br><a href="https://x.com/dken_w/status/2131810298994819306">Post</a> · <a href="https://video.twimg.com/amplify_video/2131810188583944192/vid/avc1/640x360/voCbRNZLcqLr1rdJ.mp4">Video</a> · 2026-12-12
</td>
</tr>
</table>

[All 99](works/agents-automation.md)

<a id="creative-coding"></a>

### Creative coding

Creative coding, plus code works that did not fit a narrower shelf. Showing 9 of 454.

<table>
<tr>
<td width="33%" valign="top">
<a id="aimikoda-546625"></a>
<a href="https://x.com/aimikoda/status/2131560823101546625"><img src="assets/previews/aimikoda-546625.gif" width="240" alt="An attempt to use the model as a lie detector"></a>
<br><a href="https://video.twimg.com/amplify_video/2131560308162383873/vid/avc1/640x360/rK52Q_Gbrovfp9uu.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/aimikoda/status/2131560823101546625">An attempt to use the model as a lie detector</a></b><br>
An 82-second video of the author trying the model as a lie detector; the post gives no details of the method or the result.<br>
<sub>一段 82 秒的视频，作者尝试让 GPT-6.3 Astra 充当测谎仪，帖子没说具体做法和结果。</sub><br>
<a href="https://x.com/aimikoda">@aimikoda</a>
<br><a href="https://x.com/aimikoda/status/2131560823101546625">Post</a> · <a href="https://video.twimg.com/amplify_video/2131560308162383873/vid/avc1/640x360/rK52Q_Gbrovfp9uu.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="theo-818179"></a>
<a href="https://x.com/theo/status/2131469258349818179"><img src="assets/previews/theo-818179.gif" width="240" alt="Theo's 23-minute video on GPT-6.3 Astra"></a>
<br><a href="https://video.twimg.com/amplify_video/2131468711362252800/vid/avc1/640x360/GrU_Rpp9zkGOTN1D.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/theo/status/2131469258349818179">Theo's 23-minute video on GPT-6.3 Astra</a></b><br>
A roughly 23-minute video from Theo, whose post calls it the best model ever made; it is commentary on the model rather than a single work.<br>
<sub>Theo 发布的约 23 分钟视频，帖子称它是有史以来最好的模型，内容是对模型的评价，不是单个作品。</sub><br>
<a href="https://x.com/theo">@theo</a>
<br><a href="https://x.com/theo/status/2131469258349818179">Post</a> · <a href="https://video.twimg.com/amplify_video/2131468711362252800/vid/avc1/640x360/GrU_Rpp9zkGOTN1D.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="arm-assembly-64k-demo"></a>
<a href="https://x.com/0x00B1/status/2131492760255369600"><img src="assets/previews/arm-assembly-64k-demo.gif" width="240" alt="A 64 KiB demo in ARM assembly"></a>
<br><a href="https://video.twimg.com/amplify_video/2131492364266934272/vid/avc1/640x360/Tm5AGHUnu-PAWCdg.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/0x00B1/status/2131492760255369600">A 64 KiB demo in ARM assembly</a></b><br>
A demoscene-style audiovisual piece that fits in 64 KiB, written entirely in ARM assembly to run on an M5. The author says the model wrote it in one go.<br>
<sub>一段塞进 64KiB 的 demoscene 风格视听作品，全部用 ARM 汇编写成，跑在 M5 上。作者说模型一次就写成了。</sub><br>
<a href="https://x.com/0x00B1">@0x00B1</a>
<br><a href="https://x.com/0x00B1/status/2131492760255369600">Post</a> · <a href="https://video.twimg.com/amplify_video/2131492364266934272/vid/avc1/640x360/Tm5AGHUnu-PAWCdg.mp4">Video</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="sci-fi-worlds-thread-6-3"></a>
<a href="https://x.com/davis7/status/2131482130106773628"><img src="assets/previews/sci-fi-worlds-thread-6-3.gif" width="240" alt="Sci-fi worlds, ships and a dungeon game, every asset made from scratch"></a>
<br><a href="https://video.twimg.com/amplify_video/2131474850430803968/vid/avc1/640x360/0zguKuwwyU9ygNF8.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/davis7/status/2131482130106773628">Sci-fi worlds, ships and a dungeon game, every asset made from scratch</a></b><br>
A 7-post thread. It opens with a 172-second 4K sci-fi concept film, then shows a stealth ship flying through a hangar, a first-person dungeon with three-player support, and more.<br>
<sub>一串 7 条的帖子。开头是一支 172 秒的 4K 科幻概念片，后面有飞船穿过机库的镜头、支持三人联机的第一人称地牢，等等。</sub><br>
<a href="https://x.com/davis7">@davis7</a>
<br><a href="https://x.com/davis7/status/2131482130106773628">Post</a> · <a href="https://video.twimg.com/amplify_video/2131474850430803968/vid/avc1/640x360/0zguKuwwyU9ygNF8.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="ydmdv-922905"></a>
<a href="https://x.com/ydmdv/status/2131747260471922905"><img src="assets/previews/ydmdv-922905.gif" width="240" alt="A short piece marking the GPT-6.3 release"></a>
<br><a href="https://video.twimg.com/amplify_video/2131746980464357377/vid/avc1/640x360/QG6mMCpdDxtKPv7n.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/ydmdv/status/2131747260471922905">A short piece marking the GPT-6.3 release</a></b><br>
A 27-second video the author made in Codex one morning to mark GPT-6.3's launch; the post doesn't say what it shows.<br>
<sub>作者某天早上用 Codex 做的 27 秒视频，用来庆祝 GPT-6.3 发布，帖子没说内容。</sub><br>
<a href="https://x.com/ydmdv">@ydmdv</a>
<br><a href="https://x.com/ydmdv/status/2131747260471922905">Post</a> · <a href="https://video.twimg.com/amplify_video/2131746980464357377/vid/avc1/640x360/QG6mMCpdDxtKPv7n.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="soyukke-game-368373"></a>
<a href="https://x.com/soyukke_game/status/2131515043137368373"><img src="assets/previews/soyukke-game-368373.gif" width="240" alt="A 36-second clip the author found baffling"></a>
<br><a href="https://video.twimg.com/amplify_video/2131514962858409984/vid/avc1/640x270/TlmmC05vysZp3ASq.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/soyukke_game/status/2131515043137368373">A 36-second clip the author found baffling</a></b><br>
A 36-second video; the Japanese post is only a laughing reaction and doesn't say what it shows.<br>
<sub>一段 36 秒视频；日语帖子只是笑着感叹，没说内容。</sub><br>
<a href="https://x.com/soyukke_game">@soyukke_game</a>
<br><a href="https://x.com/soyukke_game/status/2131515043137368373">Post</a> · <a href="https://video.twimg.com/amplify_video/2131514962858409984/vid/avc1/640x270/TlmmC05vysZp3ASq.mp4">Video</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="petergostev-322476"></a>
<a href="https://x.com/petergostev/status/2131487507871322476"><img src="assets/previews/petergostev-322476.gif" width="240" alt="Craig Federighi rendered in C++"></a>
<br><a href="https://video.twimg.com/amplify_video/2131487348881809411/vid/avc1/720x900/q5vLad04ii2TcaMS.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/petergostev/status/2131487507871322476">Craig Federighi rendered in C++</a></b><br>
An 18-second clip of Craig Federighi made 100% in C++ code; the author's second attempt at the same subject.<br>
<sub>一段 18 秒的片段，Craig Federighi 的形象完全用 C++ 代码做成，是作者第二次尝试这个题材。</sub><br>
<a href="https://x.com/petergostev">@petergostev</a>
<br><a href="https://x.com/petergostev/status/2131487507871322476">Post</a> · <a href="https://video.twimg.com/amplify_video/2131487348881809411/vid/avc1/720x900/q5vLad04ii2TcaMS.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="teka088-137442"></a>
<a href="https://x.com/teKa088/status/2131741919051137442"><img src="assets/previews/teka088-137442.gif" width="240" alt="Goku in Super Saiyan 3, drawn step by step"></a>
<br><a href="https://video.twimg.com/amplify_video/2131740989156929536/vid/avc1/640x360/p3bJ3e5kUvvDJGKv.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/teKa088/status/2131741919051137442">Goku in Super Saiyan 3, drawn step by step</a></b><br>
A 1-minute video showing the whole process of drawing Goku in his Super Saiyan 3 form; the author says a simple prompt produced it in 5 minutes.<br>
<sub>一段约 1 分钟的视频，完整展示超级赛亚人 3 形态悟空的绘制过程。作者说提示词很简单，5 分钟就完成了。</sub><br>
<a href="https://x.com/teKa088">@teKa088</a>
<br><a href="https://x.com/teKa088/status/2131741919051137442">Post</a> · <a href="https://video.twimg.com/amplify_video/2131740989156929536/vid/avc1/640x360/p3bJ3e5kUvvDJGKv.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="damianonotes-305428"></a>
<a href="https://x.com/DamianoNotes/status/2132060145362305428"><img src="assets/previews/damianonotes-305428.gif" width="240" alt="Something built in 3 minutes from a free starter file"></a>
<br><a href="https://video.twimg.com/amplify_video/2132059550404554752/vid/avc1/640x360/Jze77UdoDorSmr32.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/DamianoNotes/status/2132060145362305428">Something built in 3 minutes from a free starter file</a></b><br>
A 10-second demo; the author says one prompt, 3 minutes, no outside assets, starting from a free file on damkit.pages.dev. Demo linked.<br>
<sub>一段 10 秒演示；作者说一句提示、3 分钟，没有外部素材，起点是 damkit.pages.dev 的免费文件，带演示链接。</sub><br>
<a href="https://x.com/DamianoNotes">@DamianoNotes</a>
<br><a href="https://x.com/DamianoNotes/status/2132060145362305428">Post</a> · <a href="https://damkit.pages.dev/">Demo</a> · <a href="https://video.twimg.com/amplify_video/2132059550404554752/vid/avc1/640x360/Jze77UdoDorSmr32.mp4">Video</a> · 2026-12-13
</td>
</tr>
</table>

[All 454](works/creative-coding.md)

<a id="use-cases"></a>

## Use Cases

A real task explained or simulated with the model. Showing 9 of 45.

<table>
<tr>
<td width="33%" valign="top">
<a id="elietoubiana-594789"></a>
<a href="https://x.com/elietoubiana/status/2131530157823594789"><img src="assets/previews/elietoubiana-594789.gif" width="240" alt="A test on a hard set of radiology images"></a>
<br><a href="https://video.twimg.com/amplify_video/2131530101099773952/vid/avc1/640x360/yBqosYu8yjF-JhRg.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/elietoubiana/status/2131530157823594789">A test on a hard set of radiology images</a></b><br>
A 12-second clip of the model being tested on the author's hardest radiology images; the post doesn't give results.<br>
<sub>一段 12 秒片段，作者拿最难的一组放射影像测试模型，帖子没给出结果。</sub><br>
<a href="https://x.com/elietoubiana">@elietoubiana</a>
<br><a href="https://x.com/elietoubiana/status/2131530157823594789">Post</a> · <a href="https://video.twimg.com/amplify_video/2131530101099773952/vid/avc1/640x360/yBqosYu8yjF-JhRg.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="deryatr-504682"></a>
<a href="https://x.com/DeryaTR_/status/2131507984966504682"><img src="assets/previews/deryatr-504682.gif" width="240" alt="An immune cell signaling simulator"></a>
<br><a href="https://video.twimg.com/amplify_video/2131507766837530624/vid/avc1/640x360/z7fJrCqNHbKPulGa.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/DeryaTR_/status/2131507984966504682">An immune cell signaling simulator</a></b><br>
A 2-minute demo of an immune cell signaling simulator; the author believes it is the most complex one ever built.<br>
<sub>一段 2 分钟的免疫细胞信号传导模拟器演示；作者认为这是迄今最复杂的同类模拟器。</sub><br>
<a href="https://x.com/DeryaTR_">@DeryaTR_</a>
<br><a href="https://x.com/DeryaTR_/status/2131507984966504682">Post</a> · <a href="https://video.twimg.com/amplify_video/2131507766837530624/vid/avc1/640x360/z7fJrCqNHbKPulGa.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="0interestrates-908325"></a>
<a href="https://x.com/0interestrates/status/2131570192144908325"><img src="assets/previews/0interestrates-908325.gif" width="240" alt="Inside a TSMC fab, in Blender"></a>
<br><a href="https://video.twimg.com/amplify_video/2131564212166262784/vid/avc1/640x360/_bEqfmlUowBJoRJQ.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/0interestrates/status/2131570192144908325">Inside a TSMC fab, in Blender</a></b><br>
A 2.5-minute Blender tour inside a TSMC fab, which the author asked for to learn how chips are made.<br>
<sub>一段两分半钟的 Blender 漫游，带你进入台积电晶圆厂，作者想借此了解芯片怎么造。</sub><br>
<a href="https://x.com/0interestrates">@0interestrates</a>
<br><a href="https://x.com/0interestrates/status/2131570192144908325">Post</a> · <a href="https://video.twimg.com/amplify_video/2131564212166262784/vid/avc1/640x360/_bEqfmlUowBJoRJQ.mp4">Video</a> · 2026-12-12
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="rileybrown-249128"></a>
<a href="https://x.com/rileybrown/status/2132117315500249128"><img src="assets/previews/rileybrown-249128.gif" width="240" alt="Testing visual understanding, then explaining the process"></a>
<br><a href="https://video.twimg.com/amplify_video/2132117232553537536/vid/avc1/640x360/KPhfEMmwjyUUk3Aw.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/rileybrown/status/2132117315500249128">Testing visual understanding, then explaining the process</a></b><br>
A 6-minute video in which the author tests the model's visual understanding and then has it explain how it did everything.<br>
<sub>一段 6 分钟视频，作者测试模型的视觉理解，再让它解释自己是怎么做到的。</sub><br>
<a href="https://x.com/rileybrown">@rileybrown</a>
<br><a href="https://x.com/rileybrown/status/2132117315500249128">Post</a> · <a href="https://video.twimg.com/amplify_video/2132117232553537536/vid/avc1/640x360/KPhfEMmwjyUUk3Aw.mp4">Video</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="khajochi-669166"></a>
<a href="https://x.com/khajochi/status/2131963981061669166"><img src="assets/previews/khajochi-669166.gif" width="240" alt="Dance choreography blocked out with practice visuals"></a>
<br><a href="https://video.twimg.com/amplify_video/2131962438090407936/vid/avc1/720x720/25YEcBShTBRCEEiT.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/khajochi/status/2131963981061669166">Dance choreography blocked out with practice visuals</a></b><br>
A 44-second video in which the model breaks a dance routine into positions and makes visuals to practise along with, per the Thai post.<br>
<sub>一段 44 秒的视频，模型拆解一段舞蹈的走位，并生成可跟着练习的可视化画面。</sub><br>
<a href="https://x.com/khajochi">@khajochi</a>
<br><a href="https://x.com/khajochi/status/2131963981061669166">Post</a> · <a href="https://video.twimg.com/amplify_video/2131962438090407936/vid/avc1/720x720/25YEcBShTBRCEEiT.mp4">Video</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="zubububu-385295"></a>
<a href="https://x.com/zubububu/status/2132004146098385295"><img src="assets/previews/zubububu-385295.gif" width="240" alt="Comparing a score in a video with the actual playing"></a>
<br><a href="https://video.twimg.com/amplify_video/2132004019027759104/vid/avc1/720x1122/139f_3UXpe7TcyZB.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/zubububu/status/2132004146098385295">Comparing a score in a video with the actual playing</a></b><br>
An 18-second page the model produced from the request to compare a video's score with the player's actual moves and show the differences.<br>
<sub>一段 18 秒的页面，模型根据要求把视频里的谱面和实际操作做对比，并显示差异。</sub><br>
<a href="https://x.com/zubububu">@zubububu</a>
<br><a href="https://x.com/zubububu/status/2132004146098385295">Post</a> · <a href="https://video.twimg.com/amplify_video/2132004019027759104/vid/avc1/720x1122/139f_3UXpe7TcyZB.mp4">Video</a> · 2026-12-13
<details><summary>Prompt</summary><p>この動画の譜面と、実際に行っている操作を比較して違いを見れるようにして</p></details>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="vincenzolandino-018509"></a>
<a href="https://x.com/vincenzolandino/status/2131914711684018509"><img src="assets/previews/vincenzolandino-018509.gif" width="240" alt="A breakdown of the last two laps at Abu Dhabi 2021"></a>
<br><a href="https://video.twimg.com/amplify_video/2131914625197256704/vid/avc1/640x360/oy5TJNtPmDOGGhjL.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/vincenzolandino/status/2131914711684018509">A breakdown of the last two laps at Abu Dhabi 2021</a></b><br>
A 139-second video in which the model breaks down the final two laps of the 2021 Abu Dhabi race; the post says little more.<br>
<sub>一段 139 秒视频，模型拆解 2021 年阿布扎比大奖赛的最后两圈，帖子没有更多说明。</sub><br>
<a href="https://x.com/vincenzolandino">@vincenzolandino</a>
<br><a href="https://x.com/vincenzolandino/status/2131914711684018509">Post</a> · <a href="https://video.twimg.com/amplify_video/2131914625197256704/vid/avc1/640x360/oy5TJNtPmDOGGhjL.mp4">Video</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="ali-nojoumi-189081"></a>
<a href="https://x.com/ali_nojoumi/status/2131749091768189081"><img src="assets/previews/ali-nojoumi-189081.gif" width="240" alt="An HTML explainer of how a cordless drill works"></a>
<br><a href="https://video.twimg.com/amplify_video/2131745669085827072/vid/avc1/566x270/jy5aQeKKxg9S7R9v.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/ali_nojoumi/status/2131749091768189081">An HTML explainer of how a cordless drill works</a></b><br>
A 64-second look at a single HTML file the model made when asked for a general explanation of how a cordless drill works.<br>
<sub>一段 64 秒的演示，模型应要求生成一个 HTML 文件，概括讲解充电电钻的工作原理。</sub><br>
<a href="https://x.com/ali_nojoumi">@ali_nojoumi</a>
<br><a href="https://x.com/ali_nojoumi/status/2131749091768189081">Post</a> · <a href="https://video.twimg.com/amplify_video/2131745669085827072/vid/avc1/566x270/jy5aQeKKxg9S7R9v.mp4">Video</a> · 2026-12-12
</td>
<td width="33%" valign="top">
<a id="ironstevezhou-212689"></a>
<a href="https://x.com/IronSteveZhou/status/2131879416968212689"><img src="assets/previews/ironstevezhou-212689.gif" width="240" alt="Reconstructing Radiohead's opening 30 seconds in Python"></a>
<br><a href="https://video.twimg.com/amplify_video/2131878627176529920/vid/avc1/640x360/zho2-udxEg0VM48Z.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/IronSteveZhou/status/2131879416968212689">Reconstructing Radiohead's opening 30 seconds in Python</a></b><br>
A 2-minute video explaining how the first 30 seconds of Everything in Its Right Place were rebuilt in Python; the author says under 10 minutes, no Suno MCP.<br>
<sub>一段 2 分钟视频，讲解如何用 Python 重建《Everything in Its Right Place》的前 30 秒；作者说不到 10 分钟，没用 Suno MCP。</sub><br>
<a href="https://x.com/IronSteveZhou">@IronSteveZhou</a>
<br><a href="https://x.com/IronSteveZhou/status/2131879416968212689">Post</a> · <a href="https://video.twimg.com/amplify_video/2131878627176529920/vid/avc1/640x360/zho2-udxEg0VM48Z.mp4">Video</a> · 2026-12-12
<details><summary>Prompt</summary><p>Reconstruct the first 30s from Radiohead 'Everything is in its right place' and make a 2-min video explaining in detail what you did.</p></details>
</td>
</tr>
</table>

[All 45](works/use-cases.md)

<a id="prompts"></a>

## Prompts

Entries that include a public prompt. They also stay in their topic category. Showing 9 of 226.

<table>
<tr>
<td width="33%" valign="top">
<a id="most-ai-slop-video-6-3"></a>
<a href="https://x.com/MatthewBerman/status/2131483662709592168"><img src="assets/previews/most-ai-slop-video-6-3.gif" width="240" alt="“Make the most AI-slop video you possibly can”"></a>
<br><a href="https://video.twimg.com/amplify_video/2131483325835694080/vid/avc1/720x1280/nQJJF35-jk5i0Rf3.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/MatthewBerman/status/2131483662709592168">“Make the most AI-slop video you possibly can”</a></b><br>
A 60-second vertical video from a one-line prompt, posted without changes. How it was rendered is not stated.<br>
<sub>一句提示词做出的 60 秒竖屏视频，作者说没有改动。用什么渲染的，作者没说。</sub><br>
<a href="https://x.com/MatthewBerman">@MatthewBerman</a>
<br><a href="https://x.com/MatthewBerman/status/2131483662709592168">Post</a> · <a href="https://video.twimg.com/amplify_video/2131483325835694080/vid/avc1/720x1280/nQJJF35-jk5i0Rf3.mp4">Video</a> · 2026-12-11
<details><summary>Prompt</summary><p>Make the most AI-slop video you possibly can</p></details>
</td>
<td width="33%" valign="top">
<a id="tackn79-172714"></a>
<a href="https://x.com/TacKn79/status/2131744659064172714"><img src="assets/previews/tackn79-172714.gif" width="240" alt="Guitar tab written from a performance video"></a>
<br><a href="https://video.twimg.com/amplify_video/2131744611022630912/vid/avc1/640x360/_zAYY930UA3atu9t.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/TacKn79/status/2131744659064172714">Guitar tab written from a performance video</a></b><br>
The author sent the model a video from another post with just a request to write tablature; this 84-second clip shows the TAB it produced, on ChatGPT Plus.<br>
<sub>作者把另一条帖子里的视频发给模型，只说了句“做个 TAB 谱”，84 秒视频展示它写出的谱子，用的是 ChatGPT Plus。</sub><br>
<a href="https://x.com/TacKn79">@TacKn79</a>
<br><a href="https://x.com/TacKn79/status/2131744659064172714">Post</a> · <a href="https://video.twimg.com/amplify_video/2131744611022630912/vid/avc1/640x360/_zAYY930UA3atu9t.mp4">Video</a> · 2026-12-12
<details><summary>Prompt</summary><p>TAB譜作ってみて</p></details>
</td>
<td width="33%" valign="top">
<a id="akakuma0219-945746"></a>
<a href="https://x.com/akakuma0219/status/2131561938668945746"><img src="assets/previews/akakuma0219-945746.gif" width="240" alt="A pirate-ship cannon battle game in Three.js"></a>
<br><a href="https://video.twimg.com/amplify_video/2131561086994497536/vid/avc1/640x360/xvtwyqoAl0dOnjGy.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/akakuma0219/status/2131561938668945746">A pirate-ship cannon battle game in Three.js</a></b><br>
A Three.js game in which pirate ships trade cannon fire, built from a one-line request; the author says it took 20 minutes, code only, no Blender.<br>
<sub>一款海盗船互相开炮的 Three.js 游戏，来自一句话需求。作者说 20 分钟做成，只用代码，没用 Blender。</sub><br>
<a href="https://x.com/akakuma0219">@akakuma0219</a>
<br><a href="https://x.com/akakuma0219/status/2131561938668945746">Post</a> · <a href="https://video.twimg.com/amplify_video/2131561086994497536/vid/avc1/640x360/xvtwyqoAl0dOnjGy.mp4">Video</a> · 2026-12-12
<details><summary>Prompt</summary><p>海賊船で大砲で撃ち合うゲーム作って</p></details>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="lanzhiai-506400"></a>
<a href="https://x.com/LanzhiAI/status/2131782281404506400"><img src="assets/previews/lanzhiai-506400.gif" width="240" alt="A full music video for Jay Chou's Dao Xiang"></a>
<br><a href="https://video.twimg.com/amplify_video/2131781736946077696/vid/avc1/640x360/iGibU7HIoRz7Ju-v.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/LanzhiAI/status/2131782281404506400">A full music video for Jay Chou's Dao Xiang</a></b><br>
A 3:43, 1080p music video for Jay Chou's Dao Xiang from one line; the author says it took 13.5 minutes, fetched the song itself and cut 61 shots to the beat.<br>
<sub>一句话生成的周杰伦《稻香》完整 MV，3 分 43 秒、1080p。作者说用时 13 分 31 秒，自己下载音频，按节拍剪成 61 个镜头。</sub><br>
<a href="https://x.com/LanzhiAI">@LanzhiAI</a>
<br><a href="https://x.com/LanzhiAI/status/2131782281404506400">Post</a> · <a href="https://video.twimg.com/amplify_video/2131781736946077696/vid/avc1/640x360/iGibU7HIoRz7Ju-v.mp4">Video</a> · 2026-12-12
<details><summary>Prompt</summary><p>给我生成一个周杰伦稻香的 MV</p></details>
</td>
<td width="33%" valign="top">
<a id="norio-016086"></a>
<a href="https://x.com/norio/status/2132064425373016086"><img src="assets/previews/norio-016086.gif" width="240" alt="A Three.js scene with global illumination in 33 minutes"></a>
<br><a href="https://video.twimg.com/amplify_video/2132063135528067072/vid/avc1/640x360/joUIwTCs0r__upmE.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/norio/status/2132064425373016086">A Three.js scene with global illumination in 33 minutes</a></b><br>
A Three.js scene with HDR global illumination; the author says Max effort, 33 minutes, and added the plane and crows afterward. Prompt shared.<br>
<sub>带 HDR 全局光照的 Three.js 场景；作者说用 Max 档、33 分钟完成，飞机和乌鸦是后加的，并附上提示词。</sub><br>
<a href="https://x.com/norio">@norio</a>
<br><a href="https://x.com/norio/status/2132064425373016086">Post</a> · <a href="https://video.twimg.com/amplify_video/2132063135528067072/vid/avc1/640x360/joUIwTCs0r__upmE.mp4">Video</a> · 2026-12-13
<details><summary>Prompt</summary><p>Three.js を使用し、HDR対応のグローバルイルミネーション（間接光・バウンスライト）を用いて</p></details>
</td>
<td width="33%" valign="top">
<a id="odinlovis-125216"></a>
<a href="https://x.com/OdinLovis/status/2131825651758125216"><img src="assets/previews/odinlovis-125216.gif" width="240" alt="Cloud Lab, a WebGL cloud you can slice and fly through"></a>
<br><a href="https://video.twimg.com/amplify_video/2131825545273057280/vid/avc1/640x360/UeMf0iTaE0DyQdmu.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/OdinLovis/status/2131825651758125216">Cloud Lab, a WebGL cloud you can slice and fly through</a></b><br>
A WebGL library based on research into cloud light scattering: cut a cloud open, shift the sun, and fly through the opening in real time. Code and demo linked.<br>
<sub>基于云层散射光线研究做成的 WebGL 库，可以实时切开云、移动太阳并穿过缺口，附代码和演示。</sub><br>
<a href="https://x.com/OdinLovis">@OdinLovis</a>
<br><a href="https://x.com/OdinLovis/status/2131825651758125216">Post</a> · <a href="https://github.com/lovisdotio/cloud-lab">Demo</a> · <a href="https://video.twimg.com/amplify_video/2131825545273057280/vid/avc1/640x360/UeMf0iTaE0DyQdmu.mp4">Video</a> · 2026-12-12
<details><summary>Prompt</summary><p>turn research papers on how clouds scatter light into a WebGL library you can fly through.</p></details>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="baran-robin-603878"></a>
<a href="https://x.com/baran__robin/status/2131546810984603878"><img src="assets/previews/baran-robin-603878.gif" width="240" alt="A Higgsfield launch video in 26 minutes"></a>
<br><a href="https://video.twimg.com/amplify_video/2131544282443988992/vid/avc1/640x360/_MUOWTlEcDDIOISk.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/baran__robin/status/2131546810984603878">A Higgsfield launch video in 26 minutes</a></b><br>
A 30-second launch video for Higgsfield from a one-line prompt; the author says it took 26 minutes.<br>
<sub>一支 30 秒的 Higgsfield 发布视频，来自一句提示词；作者说用了 26 分钟。</sub><br>
<a href="https://x.com/baran__robin">@baran__robin</a>
<br><a href="https://x.com/baran__robin/status/2131546810984603878">Post</a> · <a href="https://video.twimg.com/amplify_video/2131544282443988992/vid/avc1/640x360/_MUOWTlEcDDIOISk.mp4">Video</a> · 2026-12-12
<details><summary>Prompt</summary><p>Create a launch video for @higgsfield_ai. Make no mistakes.</p></details>
</td>
<td width="33%" valign="top">
<a id="melothemyth777-650608"></a>
<a href="https://x.com/Melothemyth777/status/2131670599596650608"><img src="assets/previews/melothemyth777-650608.gif" width="240" alt="A Ferrari 458 Italia V8 engine build video"></a>
<br><a href="https://video.twimg.com/amplify_video/2131670207110217728/vid/avc1/640x360/vBHfIxMGKUZJ6ly3.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/Melothemyth777/status/2131670599596650608">A Ferrari 458 Italia V8 engine build video</a></b><br>
A 90-second video starting with building the 458 Italia's V8; the author says one prompt and 2 hours 11 minutes on the ultra setting.<br>
<sub>一段 90 秒视频，从组装 458 Italia 的 V8 发动机开始；作者说一句提示、ultra 档跑了 2 小时 11 分钟。</sub><br>
<a href="https://x.com/Melothemyth777">@Melothemyth777</a>
<br><a href="https://x.com/Melothemyth777/status/2131670599596650608">Post</a> · <a href="https://video.twimg.com/amplify_video/2131670207110217728/vid/avc1/640x360/vBHfIxMGKUZJ6ly3.mp4">Video</a> · 2026-12-12
<details><summary>Prompt</summary><p>Ferrari 458 Italia’nın V8 motorunu inşa ederek başla.</p></details>
</td>
<td width="33%" valign="top">
<a id="rezait00-663501"></a>
<a href="https://x.com/RezAIT00/status/2131490871396663501"><img src="assets/previews/rezait00-663501.gif" width="240" alt="An FPS and trailer made in 18 minutes"></a>
<br><a href="https://video.twimg.com/amplify_video/2131490352137646080/vid/avc1/640x360/UbWg26JLz5Ziq750.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/RezAIT00/status/2131490871396663501">An FPS and trailer made in 18 minutes</a></b><br>
A 26-second video of a first-person shooter plus a trailer, from a prompt asking for an ultra-realistic FPS; the author says it took 18 minutes.<br>
<sub>一段 26 秒视频，展示一款第一人称射击游戏和它的预告片，提示词要求超写实 FPS；作者说用了 18 分钟。</sub><br>
<a href="https://x.com/RezAIT00">@RezAIT00</a>
<br><a href="https://x.com/RezAIT00/status/2131490871396663501">Post</a> · <a href="https://video.twimg.com/amplify_video/2131490352137646080/vid/avc1/640x360/UbWg26JLz5Ziq750.mp4">Video</a> · 2026-12-11
<details><summary>Prompt</summary><p>MAKE AN FPS, EVERYTHING ULTRA REALISTIC then make a beautiful trailer mp4</p></details>
</td>
</tr>
</table>

[All 226](works/prompts.md)

<a id="tutorials"></a>

## Tutorials & Guides

Tutorials, migration notes, and how-to writeups. Showing 7 of 7.

<table>
<tr>
<td width="33%" valign="top">
<a id="cpp-3d-styles"></a>
<p><em>No still preview</em></p>
<b><a href="https://github.com/petergpt/cpp-3d-styles">C++ 3D styles: 630 looks for code videos</a></b><br>
630 animation styles, each with a six-second film, a look recipe and the C++ that rendered it, plus a Code to Video agent skill.<br>
<sub>630 种动画风格，每种都有一段 6 秒样片、画风配方和渲染它的 C++ 代码，另附一个「代码转视频」Agent skill。</sub><br>
@Peter Gostev
<br><a href="https://github.com/petergpt/cpp-3d-styles">Post</a>
</td>
<td width="33%" valign="top">
<a id="davidondrej-gpt-review-skill"></a>
<p><em>No still preview</em></p>
<b><a href="https://github.com/davidondrej/skills">gpt-review: a second-opinion code review skill</a></b><br>
A set of agent skills; gpt-review launches an independent GPT‑6.3 Astra code review and returns it as is.<br>
<sub>一组 Agent skill；其中 gpt-review 会另起一个 GPT‑6.3 Astra 做独立代码审查，原样返回结果。</sub><br>
@David Ondrej
<br><a href="https://github.com/davidondrej/skills">Post</a>
</td>
<td width="33%" valign="top">
<a id="directing-a-launch-video"></a>
<p><em>No still preview</em></p>
<b><a href="https://x.com/dkundel/status/2131522632688291959">Directing GPT‑6.3 Astra to make its own launch video</a></b><br>
An article by an OpenAI developer-experience engineer: the concept brief, a HyperFrames motion library, and the rounds of feedback in one Codex thread.<br>
<sub>一位 OpenAI 开发者体验工程师的长文：创意简报、HyperFrames 动效库，以及在同一个 Codex 线程里一轮轮给反馈的过程。</sub><br>
@Dominik Kundel
<br><a href="https://x.com/dkundel/status/2131522632688291959">Post</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="migrate-to-responses"></a>
<p><em>No still preview</em></p>
<b><a href="https://developers.openai.com/api/docs/guides/migrate-to-responses">Migrate to the Responses API</a></b><br>
How Chat Completions maps onto Responses. The examples use gpt-6.3-astra.<br>
<sub>Chat Completions 如何对应到 Responses。示例使用 gpt-6.3-astra。</sub><br>
<a href="https://openai.com">@OpenAI</a>
<br><a href="https://developers.openai.com/api/docs/guides/migrate-to-responses">Post</a>
</td>
<td width="33%" valign="top">
<a id="migration-guide-audit-prompt"></a>
<p><em>No still preview</em></p>
<b><a href="https://x.com/Voxyz_ai/status/2131467351472365956">OpenAI’s 6.3 guide in short, with a prompt to audit your setup</a></b><br>
The migration guide boiled down (persistent mode, audio and video, the removed Pro and Ultrafast modes) and a prompt that checks your setup against it.<br>
<sub>把官方迁移指南浓缩成要点（持续模式、音视频、去掉的 Pro 和 Ultrafast 模式），再给一段对照它检查你现有配置的提示词。</sub><br>
@Vox
<br><a href="https://x.com/Voxyz_ai/status/2131467351472365956">Post</a>
</td>
<td width="33%" valign="top">
<a id="music-practice-with-audio-video"></a>
<p><em>No still preview</em></p>
<b><a href="https://x.com/sound4movement/status/2131466762399162531">Using 6.3’s hearing for music practice</a></b><br>
An article by a musician from the early test group: practice feedback, ear-training tools he built, and Blender animations of hands and piano action made from performance video.<br>
<sub>早期测试组里一位音乐人的长文：练琴反馈、他自己做的练耳工具，以及根据演奏视频做的手部和钢琴机械 Blender 动画。</sub><br>
@Michael Wall
<br><a href="https://x.com/sound4movement/status/2131466762399162531">Post</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="two-prompts-sutro-baths"></a>
<p><em>No still preview</em></p>
<b><a href="https://x.com/sharifshameem/status/2131472455046930477">The two prompts behind the Sutro Baths Blender scene</a></b><br>
The author explains the method: one prompt to recreate the building, a second telling the model to keep improving it until it looked photorealistic. His X bio says he works at Ope…<br>
<sub>作者讲做法：一句让模型复原建筑，第二句让它一直改到像照片为止。他的 X 简介写着在 OpenAI 工作。</sub><br>
@Sharif Shameem
<br><a href="https://x.com/sharifshameem/status/2131472455046930477">Post</a>
</td>
<td width="33%" valign="top"></td>
<td width="33%" valign="top"></td>
</tr>
</table>

[All 7](works/tutorials.md)

<a id="benchmarks"></a>

## Benchmarks & Evaluations

Evaluations and benchmarks. Scores belong to the publisher, not to this list. Showing 9 of 11.

<table>
<tr>
<td width="33%" valign="top">
<a id="arena-webdev-6-3"></a>
<p><em>No still preview</em></p>
<b><a href="https://x.com/arena/status/2131473765905363080">Arena: first in Code Arena WebDev</a></b><br>
From people voting between two models’ builds, GPT‑6.3 Astra (Max) ranked first on the WebDev board with 1829 points.<br>
<sub>按人们在两个模型作品之间的投票，GPT‑6.3 Astra（Max）在 WebDev 榜上以 1829 分排第一。</sub><br>
@Arena
<br><a href="https://x.com/arena/status/2131473765905363080">Post</a>
</td>
<td width="33%" valign="top">
<a id="artificial-analysis-6-3"></a>
<p><em>No still preview</em></p>
<b><a href="https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence">Artificial Analysis: Intelligence Index results</a></b><br>
Independent runs: 64 at max effort, one point behind Claude Fable 5.2, about $6.13 per task, per-eval scores, and a higher hallucination rate than 6.2.<br>
<sub>第三方实测：max 档 64 分，比 Claude Fable 5.2 低 1 分，每个任务约 $6.13，附各项分数，幻觉率比 6.2 高。</sub><br>
<a href="https://artificialanalysis.ai">@Artificial Analysis</a>
<br><a href="https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence">Post</a>
</td>
<td width="33%" valign="top">
<a id="bug-hunt-bench"></a>
<p><em>No still preview</em></p>
<b><a href="https://github.com/phuryn/bug-hunt-bench">Bug Hunt Bench</a></b><br>
105 real bugs in two production repositories; GPT‑6.3 Astra at max effort leads with 64.7, with the time and cost of each run.<br>
<sub>两个真实生产仓库里的 105 个 bug；GPT‑6.3 Astra（max）以 64.7 分领先，附每次运行的时间和花费。</sub><br>
@phuryn
<br><a href="https://github.com/phuryn/bug-hunt-bench">Post</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="clocktower-eval"></a>
<p><em>No still preview</em></p>
<b><a href="https://github.com/dwarkeshsp/clocktower">Blood on the Clocktower eval</a></b><br>
A social-deduction game eval; GPT‑6.3 Astra tops the table after 226 games played on release day.<br>
<sub>社交推理桌游评测；发布当天打了 226 局，GPT‑6.3 Astra 排第一。</sub><br>
@Dwarkesh Patel
<br><a href="https://github.com/dwarkeshsp/clocktower">Post</a>
</td>
<td width="33%" valign="top">
<a id="coderabbit-code-review-6-3"></a>
<p><em>No still preview</em></p>
<b><a href="https://www.coderabbit.ai/blog/gpt-6-3-astra-code-review">CodeRabbit: 6.3 as a code reviewer</a></b><br>
A review test on 69 known open-source bugs: it caught 65.2% and 72.5% in two runs, and comment precision rose from 12.2% (6.2) to 31.5%.<br>
<sub>在 69 个已知开源 bug 上的审查测试：两次分别抓到 65.2% 和 72.5%，评论准确率从 6.2 的 12.2% 升到 31.5%。</sub><br>
@CodeRabbit
<br><a href="https://www.coderabbit.ai/blog/gpt-6-3-astra-code-review">Post</a>
</td>
<td width="33%" valign="top">
<a id="lechmazur-nyt-connections"></a>
<p><em>No still preview</em></p>
<b><a href="https://github.com/lechmazur/nyt-connections">NYT Connections benchmark</a></b><br>
940 NYT Connections puzzles with extra trick words; GPT‑6.3 Astra (high) scores 98.58%.<br>
<sub>940 道加了干扰词的 NYT Connections 谜题；GPT‑6.3 Astra（high）得分 98.58%。</sub><br>
@Lech Mazur
<br><a href="https://github.com/lechmazur/nyt-connections">Post</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="lechmazur-writing"></a>
<p><em>No still preview</em></p>
<b><a href="https://github.com/lechmazur/writing">Creative-writing benchmark</a></b><br>
Stories must use ten required elements; GPT‑6.3 Astra (high) ranks first.<br>
<sub>故事必须用上 10 个指定元素；GPT‑6.3 Astra（high）排第一。</sub><br>
@Lech Mazur
<br><a href="https://github.com/lechmazur/writing">Post</a>
</td>
<td width="33%" valign="top">
<a id="nagi-bench"></a>
<p><em>No still preview</em></p>
<b><a href="https://github.com/nagi-studio/nagi-bench">NAGI Bench: one prompt, many models</a></b><br>
The same prompt across models and harnesses, with runnable outputs side by side, including 35 GPT‑6.3 Astra runs in Codex CLI.<br>
<sub>同一段提示词交给不同模型和框架，产出可以直接打开对比，其中有 35 次 GPT‑6.3 Astra 在 Codex CLI 里的运行。</sub><br>
@NAGI STUDIO
<br><a href="https://github.com/nagi-studio/nagi-bench">Post</a>
</td>
<td width="33%" valign="top">
<a id="pelecanus"></a>
<p><em>No still preview</em></p>
<b><a href="https://github.com/niaonao/pelecanus">Pelecanus: the same 3D scene across models</a></b><br>
A gallery of three.js “pelican riding a bicycle” scenes from many models, with GPT‑6.3 Astra Ultra and Max builds added on Dec 12.<br>
<sub>各模型做的 three.js「鹈鹕骑车」场景合集，12 月 12 日加入了 GPT‑6.3 Astra Ultra 和 Max 两版。</sub><br>
@niaonao
<br><a href="https://github.com/niaonao/pelecanus">Post</a>
</td>
</tr>
</table>

[All 11](works/benchmarks.md)

<a id="comparisons"></a>

## Comparisons

The same task across more than one model. Showing 9 of 395.

<table>
<tr>
<td width="33%" valign="top">
<a id="motion-so-025830"></a>
<a href="https://x.com/motion_so/status/2131491238235025830"><img src="assets/previews/motion-so-025830.gif" width="240" alt="Video editing: GPT-6.3 Astra, GPT-6.2 and Opus 5.5"></a>
<br><a href="https://video.twimg.com/amplify_video/2131491206672842752/vid/avc1/640x360/FaVxXAq8XOR1Qqcv.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/motion_so/status/2131491238235025830">Video editing: GPT-6.3 Astra, GPT-6.2 and Opus 5.5</a></b><br>
A 78-second comparison of three models on video editing, all run in the Motion harness.<br>
<sub>一段 78 秒的对比，三个模型做视频剪辑，都在 Motion 环境里运行。</sub><br>
<a href="https://x.com/motion_so">@motion_so</a>
<br><a href="https://x.com/motion_so/status/2131491238235025830">Post</a> · <a href="https://video.twimg.com/amplify_video/2131491206672842752/vid/avc1/640x360/FaVxXAq8XOR1Qqcv.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="backplaneworks-888772"></a>
<a href="https://x.com/BackplaneWorks/status/2131511128861888772"><img src="assets/previews/backplaneworks-888772.gif" width="240" alt="Astra against other near-top models, designed in Backplane"></a>
<br><a href="https://video.twimg.com/amplify_video/2131510699100651520/vid/avc1/720x720/smLKMWytpb5tNvz_.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/BackplaneWorks/status/2131511128861888772">Astra against other near-top models, designed in Backplane</a></b><br>
A 69-second comparison of Astra with other leading models including Claude Fable, with the comparison designed in Backplane.<br>
<sub>一段 69 秒对比，把 Astra 与包括 Claude Fable 在内的其他领先模型比较，对比页面在 Backplane 里设计。</sub><br>
<a href="https://x.com/BackplaneWorks">@BackplaneWorks</a>
<br><a href="https://x.com/BackplaneWorks/status/2131511128861888772">Post</a> · <a href="https://video.twimg.com/amplify_video/2131510699100651520/vid/avc1/720x720/smLKMWytpb5tNvz_.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="liu8in-397812"></a>
<a href="https://x.com/liu8in/status/2131468278065397812"><img src="assets/previews/liu8in-397812.gif" width="240" alt="Astra vs Opus 5.5 on a reference video"></a>
<br><a href="https://video.twimg.com/amplify_video/2131468061320581120/vid/avc1/720x1280/BS-FsMjyOQmW_kHW.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/liu8in/status/2131468278065397812">Astra vs Opus 5.5 on a reference video</a></b><br>
A 31-second side-by-side of both models recreating a reference video from another account; the author says Astra won by a wide margin.<br>
<sub>一段 31 秒并排对比，两个模型复现另一账号的参考视频；作者说 Astra 遥遥领先。</sub><br>
<a href="https://x.com/liu8in">@liu8in</a>
<br><a href="https://x.com/liu8in/status/2131468278065397812">Post</a> · <a href="https://video.twimg.com/amplify_video/2131468061320581120/vid/avc1/720x1280/BS-FsMjyOQmW_kHW.mp4">Video</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="kunchenguid-783486"></a>
<a href="https://x.com/kunchenguid/status/2131960149325783486"><img src="assets/previews/kunchenguid-783486.gif" width="240" alt="A 2-hour coding session, Astra versus Fable 5.2"></a>
<br><a href="https://video.twimg.com/amplify_video/2131943939603382272/vid/avc1/640x360/eUCHZYt8Sh9tQh_Y.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/kunchenguid/status/2131960149325783486">A 2-hour coding session, Astra versus Fable 5.2</a></b><br>
A two-hour continuous session comparing both models head to head, launching a Cloudflare site end to end and building an agent skill.<br>
<sub>一场两小时的连续编程对比，两个模型正面较量，从头到尾在 Cloudflare 上线网站并做一个代理技能。</sub><br>
<a href="https://x.com/kunchenguid">@kunchenguid</a>
<br><a href="https://x.com/kunchenguid/status/2131960149325783486">Post</a> · <a href="https://video.twimg.com/amplify_video/2131943939603382272/vid/avc1/640x360/eUCHZYt8Sh9tQh_Y.mp4">Video</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="emollick-802165"></a>
<a href="https://x.com/emollick/status/2131471744556802165"><img src="assets/previews/emollick-802165.gif" width="240" alt="Early impressions: GPT-6.3 Astra versus GPT-6.2"></a>
<br><a href="https://video.twimg.com/amplify_video/2131471142825144320/vid/avc1/640x360/h8E-5H4easd56xCs.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/emollick/status/2131471744556802165">Early impressions: GPT-6.3 Astra versus GPT-6.2</a></b><br>
A 38-second clip alongside the author's early testing, saying Astra is more steerable and far more pleasant to use than GPT-6.2.<br>
<sub>一段 38 秒视频，配作者的早期测试感受：Astra 比 GPT-6.2 更好控制，用起来更舒服。</sub><br>
<a href="https://x.com/emollick">@emollick</a>
<br><a href="https://x.com/emollick/status/2131471744556802165">Post</a> · <a href="https://video.twimg.com/amplify_video/2131471142825144320/vid/avc1/640x360/h8E-5H4easd56xCs.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="0chob-712981"></a>
<a href="https://x.com/0chob/status/2130723847787712981"><img src="assets/previews/0chob-712981.gif" width="240" alt="Red supercar on Christmas night: Astra vs Opus 5.6"></a>
<br><a href="https://video.twimg.com/amplify_video/2130687117881647104/vid/avc1/720x900/lJvXw7Ed1Tw_k3yp.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/0chob/status/2130723847787712981">Red supercar on Christmas night: Astra vs Opus 5.6</a></b><br>
Two models given one Three.js prompt for a 20-second red supercar heading home at Christmas; the author says Astra looks far better.<br>
<sub>两个模型用同一提示词：用 Three.js 做 20 秒红色跑车圣诞夜回家；作者认为 Astra 的画面好得多。</sub><br>
<a href="https://x.com/0chob">@0chob</a>
<br><a href="https://x.com/0chob/status/2130723847787712981">Post</a> · <a href="https://video.twimg.com/amplify_video/2130687117881647104/vid/avc1/720x900/lJvXw7Ed1Tw_k3yp.mp4">Video</a> · 2026-12-09
<details><summary>Prompt</summary><p>a red supercar driving home on christmas night. three.js, 20 seconds</p></details>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="hhajiminb-039480"></a>
<a href="https://x.com/HHAJIMINB/status/2129348166936039480"><img src="assets/previews/hhajiminb-039480.gif" width="240" alt="GPT-6.3 Astra and Opus 5.6 compared"></a>
<br><a href="https://video.twimg.com/amplify_video/2129304467287748608/vid/avc1/720x900/L12btOB8XZzDclF5.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/HHAJIMINB/status/2129348166936039480">GPT-6.3 Astra and Opus 5.6 compared</a></b><br>
A 21-second side-by-side; the author says the gap favoured GPT-6.3 Astra, though the post doesn't state the task.<br>
<sub>一段 21 秒的并排对比，作者说 GPT-6.3 Astra 明显领先，但没说明具体任务。</sub><br>
<a href="https://x.com/HHAJIMINB">@HHAJIMINB</a>
<br><a href="https://x.com/HHAJIMINB/status/2129348166936039480">Post</a> · <a href="https://video.twimg.com/amplify_video/2129304467287748608/vid/avc1/720x900/L12btOB8XZzDclF5.mp4">Video</a> · 2026-12-05
</td>
<td width="33%" valign="top">
<a id="remake___-282207"></a>
<a href="https://x.com/Remake___/status/2132737027045282207"><img src="https://pbs.twimg.com/media/HZkAUMmbwAEnMc0.jpg" width="240" alt="A one-shot Blender modeling test: Astra vs DeepSeek"></a>
<br>
<b><a href="https://x.com/Remake___/status/2132737027045282207">A one-shot Blender modeling test: Astra vs DeepSeek</a></b><br>
A one-shot Blender modeling comparison in which each model renders, reviews and revises on its own, comparing GPT-6.3 Astra (Extra) with DeepSeek-V4.1-Flash.<br>
<sub>一次 Blender 建模对比测试，每个模型只收到一次提示词，自己渲染、检查和修改，比较 GPT-6.3 Astra（Extra）和 DeepSeek-V4.1-Flash。</sub><br>
<a href="https://x.com/Remake___">@Remake___</a>
<br><a href="https://x.com/Remake___/status/2132737027045282207">Post</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="bilalgreyrat-711576"></a>
<a href="https://x.com/BilalGreyrat/status/2131612662324711576"><img src="assets/previews/bilalgreyrat-711576.gif" width="240" alt="Fable 5.2 vs GPT-6.3 Astra on one prompt"></a>
<br><a href="https://video.twimg.com/amplify_video/2131492966506074112/vid/avc1/720x810/87E9M7ym8QVRO9qM.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/BilalGreyrat/status/2131612662324711576">Fable 5.2 vs GPT-6.3 Astra on one prompt</a></b><br>
A 65-second side-by-side of both models on the same prompt, which the post doesn't state; the author says OpenAI is back.<br>
<sub>一段 65 秒的并排对比，两个模型用同一提示词，帖子没说提示词；作者说 OpenAI 回来了。</sub><br>
<a href="https://x.com/BilalGreyrat">@BilalGreyrat</a>
<br><a href="https://x.com/BilalGreyrat/status/2131612662324711576">Post</a> · <a href="https://video.twimg.com/amplify_video/2131492966506074112/vid/avc1/720x810/87E9M7ym8QVRO9qM.mp4">Video</a> · 2026-12-12
</td>
</tr>
</table>

[All 395](works/comparisons.md)

<a id="tools"></a>

## Tools & Integrations

Clients, SDKs, and integrations. Showing 9 of 11.

<table>
<tr>
<td width="33%" valign="top">
<a id="beyondctx-368430"></a>
<a href="https://x.com/BeyondCtx/status/2132664442106368430"><img src="assets/previews/beyondctx-368430.gif" width="240" alt="live2D-creator, a skill that turns an illustration into a Live2D model"></a>
<br><a href="https://video.twimg.com/amplify_video/2132578542668136448/vid/avc1/640x360/bxh4wbL1pFyxGGkA.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/BeyondCtx/status/2132664442106368430">live2D-creator, a skill that turns an illustration into a Live2D model</a></b><br>
An open-source Agent Skill, live2D-creator, that helps GPT-6.3 Astra plan layers, separate them and build an initial Live2D rig from a single illustration, shown with a blinking d…<br>
<sub>开源 Agent Skill「live2D-creator」，帮助 GPT-6.3 Astra 从一张插画规划分层、拆分图层并建立初始 Live2D 绑定，示例是一个会眨眼的龙娘模型。</sub><br>
<a href="https://x.com/BeyondCtx">@BeyondCtx</a>
<br><a href="https://x.com/BeyondCtx/status/2132664442106368430">Post</a> · <a href="https://video.twimg.com/amplify_video/2132578542668136448/vid/avc1/640x360/bxh4wbL1pFyxGGkA.mp4">Video</a> · 2026-12-15
</td>
<td width="33%" valign="top">
<a id="a-fable-of-codexes"></a>
<p><em>No still preview</em></p>
<b><a href="https://github.com/jvogan/a-fable-of-codexes">A Fable of Codexes: Claude runs a team of 6.3 workers</a></b><br>
Claude Code skills in which Claude Fable 5.2 plans the work and hands it to parallel Codex workers running GPT‑6.3 Astra, with a review before each merge.<br>
<sub>一组 Claude Code skill：让 Claude Fable 5.2 拆分任务，派给并行跑 GPT‑6.3 Astra 的 Codex 工人，每次合并前都有审查。</sub><br>
@jvogan
<br><a href="https://github.com/jvogan/a-fable-of-codexes">Post</a>
</td>
<td width="33%" valign="top">
<a id="antigravity-codex-worker"></a>
<p><em>No still preview</em></p>
<b><a href="https://github.com/lbc9168/antigravity-codex-worker">antigravity-codex-worker</a></b><br>
An Antigravity skill that runs the local Codex CLI as a sandboxed worker, using GPT‑6.3 Astra at medium effort by default.<br>
<sub>一个 Antigravity skill：把本地 Codex CLI 当作沙箱里的工人来调用，默认用 GPT‑6.3 Astra、medium 推理强度。</sub><br>
@lbc9168
<br><a href="https://github.com/lbc9168/antigravity-codex-worker">Post</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="chatgpt"></a>
<p><em>No still preview</em></p>
<b><a href="https://chatgpt.com/">ChatGPT</a></b><br>
The launch post says GPT-6.3 Astra is rolling out here for Plus, Pro, Business, Edu, and Enterprise.<br>
<sub>发布说明写明，Plus、Pro、Business、Edu、Enterprise 会在这里用上 GPT-6.3 Astra。</sub><br>
<a href="https://openai.com">@OpenAI</a>
<br><a href="https://chatgpt.com/">Post</a>
</td>
<td width="33%" valign="top">
<a id="chatgpt-codex"></a>
<p><em>No still preview</em></p>
<b><a href="https://chatgpt.com/codex">Codex in ChatGPT</a></b><br>
Codex product page in ChatGPT.<br>
<sub>ChatGPT 中的 Codex 产品页。</sub><br>
<a href="https://openai.com">@OpenAI</a>
<br><a href="https://chatgpt.com/codex">Post</a>
</td>
<td width="33%" valign="top">
<a id="math-to-manim"></a>
<p><em>No still preview</em></p>
<b><a href="https://github.com/HarleyCoops/Math-To-Manim">Math-To-Manim: math animations, with a 6.3 package</a></b><br>
A text-to-Manim pipeline for math and physics animations; its GPT‑6.3 Astra package plans the concepts, storyboards them and checks the renders.<br>
<sub>从文字生成 Manim 数学和物理动画的流水线；GPT‑6.3 Astra 版负责梳理概念、画分镜、检查渲染结果。</sub><br>
@HarleyCoops
<br><a href="https://github.com/HarleyCoops/Math-To-Manim">Post</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="openai-codex-cli"></a>
<p><em>No still preview</em></p>
<b><a href="https://github.com/openai/codex">Codex CLI</a></b><br>
OpenAI’s open-source coding agent; from release 0.177.3 its default model is GPT‑6.3 Astra.<br>
<sub>OpenAI 开源的编程 Agent；0.177.3 版起默认模型就是 GPT‑6.3 Astra。</sub><br>
<a href="https://openai.com">@OpenAI</a>
<br><a href="https://github.com/openai/codex">Post</a>
</td>
<td width="33%" valign="top">
<a id="openai-node"></a>
<p><em>No still preview</em></p>
<b><a href="https://github.com/openai/openai-node">openai-node</a></b><br>
Official Node.js SDK used in the API examples.<br>
<sub>API 示例使用的官方 Node.js SDK。</sub><br>
<a href="https://github.com/openai">@openai</a>
<br><a href="https://github.com/openai/openai-node">Post</a>
</td>
<td width="33%" valign="top">
<a id="openai-python"></a>
<p><em>No still preview</em></p>
<b><a href="https://github.com/openai/openai-python">openai-python</a></b><br>
Official Python SDK used in the API examples.<br>
<sub>API 示例使用的官方 Python SDK。</sub><br>
<a href="https://github.com/openai">@openai</a>
<br><a href="https://github.com/openai/openai-python">Post</a>
</td>
</tr>
</table>

[All 11](works/tools.md)

<a id="official"></a>

## Official Resources

Pages published by OpenAI. Showing 9 of 22.

<table>
<tr>
<td width="33%" valign="top">
<a id="gpt-6-3-astra-launch-film"></a>
<a href="https://x.com/OpenAI/status/2131466959531442389"><img src="https://pbs.twimg.com/media/HZSqUCta8AA8gsE.jpg" width="240" alt="The launch film 6.3 Astra made itself"></a>
<br>
<b><a href="https://x.com/OpenAI/status/2131466959531442389">The launch film 6.3 Astra made itself</a></b><br>
OpenAI's launch film for the model. OpenAI says the model made it end to end. We have not found a public account of how it was made, or how much people steered it.<br>
<sub>OpenAI 给这个模型做的发布片。OpenAI 说片子是模型自己从头做到尾的。我们没找到公开的制作过程，也不知道人参与了多少。</sub><br>
<a href="https://x.com/OpenAI">@OpenAI</a>
<br><a href="https://x.com/OpenAI/status/2131466959531442389">Post</a> · <a href="https://openai.com/index/introducing-gpt-6-3-astra">Demo</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="openaidevs-945381"></a>
<a href="https://x.com/OpenAIDevs/status/2131467777986945381"><img src="https://pbs.twimg.com/media/HZR-9F9bcAADf1_.jpg" width="240" alt="OpenAI Devs launch video for GPT-6.3 Astra"></a>
<br>
<b><a href="https://x.com/OpenAIDevs/status/2131467777986945381">OpenAI Devs launch video for GPT-6.3 Astra</a></b><br>
A 76-second launch video from @OpenAIDevs presenting GPT-6.3 Astra as its top model for coding, design and professional work.<br>
<sub>OpenAI Devs 发布的 76 秒介绍视频，称 GPT-6.3 Astra 是面向编程、设计和专业工作的新旗舰模型。</sub><br>
<a href="https://x.com/OpenAIDevs">@OpenAIDevs</a>
<br><a href="https://x.com/OpenAIDevs/status/2131467777986945381">Post</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="chatgpt-140040"></a>
<a href="https://x.com/ChatGPT/status/2131482018211140040"><img src="assets/previews/chatgpt-140040.gif" width="240" alt="ChatGPT's comparison of GPT-6.3 Astra and GPT-6.2"></a>
<br><a href="https://video.twimg.com/amplify_video/2131481596868100097/vid/avc1/640x360/LJyvOU6LzVFVN900.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/ChatGPT/status/2131482018211140040">ChatGPT's comparison of GPT-6.3 Astra and GPT-6.2</a></b><br>
A 49-second video from the ChatGPT account setting GPT-6.3 Astra against GPT-6.2, with a demo link; the post doesn't say what task they were given.<br>
<sub>ChatGPT 官方账号的 49 秒视频，对比 GPT-6.3 Astra 与 GPT-6.2，附演示链接，没说比的是什么任务。</sub><br>
<a href="https://x.com/ChatGPT">@ChatGPT</a>
<br><a href="https://x.com/ChatGPT/status/2131482018211140040">Post</a> · <a href="https://openai.com/index/introducing-gpt-6-3-astra">Demo</a> · <a href="https://video.twimg.com/amplify_video/2131481596868100097/vid/avc1/640x360/LJyvOU6LzVFVN900.mp4">Video</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="openai-823298"></a>
<a href="https://x.com/OpenAI/status/2131478217202823298"><img src="https://pbs.twimg.com/media/HZSqgcpa8AAqene.jpg" width="240" alt="OpenAI demo of Astra perceiving motion and sound"></a>
<br>
<b><a href="https://x.com/OpenAI/status/2131478217202823298">OpenAI demo of Astra perceiving motion and sound</a></b><br>
A 75-second video from OpenAI showing GPT-6.3 Astra taking in motion and sound directly, which OpenAI says its models could not do before.<br>
<sub>OpenAI 发布的 75 秒视频，演示 GPT-6.3 Astra 直接感知画面里的动作和声音，OpenAI 称这是首次做到。</sub><br>
<a href="https://x.com/OpenAI">@OpenAI</a>
<br><a href="https://x.com/OpenAI/status/2131478217202823298">Post</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="chatgpt-703535"></a>
<a href="https://x.com/ChatGPT/status/2131516978896703535"><img src="assets/previews/chatgpt-703535.gif" width="240" alt="ChatGPT account reel of community GPT-6.3 Astra builds"></a>
<br><a href="https://video.twimg.com/amplify_video/2131516150018404352/vid/avc1/640x360/BrA18fuxUgt06kby.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/ChatGPT/status/2131516978896703535">ChatGPT account reel of community GPT-6.3 Astra builds</a></b><br>
A 60-second reel from the ChatGPT account of things people built with the model, with sound; the post names GPT-6.2 for comparison.<br>
<sub>ChatGPT 官方账号发布的 60 秒集锦，展示大家用该模型做的作品，带声音。</sub><br>
<a href="https://x.com/ChatGPT">@ChatGPT</a>
<br><a href="https://x.com/ChatGPT/status/2131516978896703535">Post</a> · <a href="https://video.twimg.com/amplify_video/2131516150018404352/vid/avc1/640x360/BrA18fuxUgt06kby.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="openaidevs-729453"></a>
<a href="https://x.com/OpenAIDevs/status/2131497013447729453"><img src="https://pbs.twimg.com/media/HZSZUR3WoAALTJA.jpg" width="240" alt="Audio and video understanding in Codex and the APIs"></a>
<br>
<b><a href="https://x.com/OpenAIDevs/status/2131497013447729453">Audio and video understanding in Codex and the APIs</a></b><br>
A 151-second OpenAI Devs video with demos of the model taking in audio and video, in Codex and in two of the company's APIs.<br>
<sub>OpenAI Devs 的 151 秒视频，带演示，介绍模型在 Codex 以及 Responses 和 Agents 两个 API 中理解音频与视频。</sub><br>
<a href="https://x.com/OpenAIDevs">@OpenAIDevs</a>
<br><a href="https://x.com/OpenAIDevs/status/2131497013447729453">Post</a> · <a href="https://developers.openai.com/api/docs/guides/audio-understanding">Demo</a> · 2026-12-11
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="openaidevs-320247"></a>
<a href="https://x.com/OpenAIDevs/status/2131467829304320247"><img src="https://pbs.twimg.com/media/HZR_MAia4AAVZ_z.jpg" width="240" alt="Persistent mode in Codex and the API"></a>
<br>
<b><a href="https://x.com/OpenAIDevs/status/2131467829304320247">Persistent mode in Codex and the API</a></b><br>
A 17-second OpenAI Devs demo of persistent mode, letting the model work to a deadline or without interruption until done; demo linked.<br>
<sub>OpenAI Devs 的 17 秒演示，介绍 persistent 模式：可设定期限，也可让模型不间断工作到任务完成，附演示。</sub><br>
<a href="https://x.com/OpenAIDevs">@OpenAIDevs</a>
<br><a href="https://x.com/OpenAIDevs/status/2131467829304320247">Post</a> · <a href="https://openai.com/index/introducing-gpt-6-3-astra">Demo</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="chatgpt-882591"></a>
<a href="https://x.com/ChatGPT/status/2131482222347882591"><img src="assets/previews/chatgpt-882591.gif" width="240" alt="ChatGPT's video on GPT-6.3 Astra as a collaborator"></a>
<br><a href="https://video.twimg.com/amplify_video/2131482020492824576/vid/avc1/480x360/GBvj_0tHubi0HPA7.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/ChatGPT/status/2131482222347882591">ChatGPT's video on GPT-6.3 Astra as a collaborator</a></b><br>
A 28-second ChatGPT video presenting the model as faster and a better collaborator that communicates clearly and uses your context.<br>
<sub>ChatGPT 官方的 28 秒视频，介绍该模型更快、更善于协作，沟通清晰并能用好上下文。</sub><br>
<a href="https://x.com/ChatGPT">@ChatGPT</a>
<br><a href="https://x.com/ChatGPT/status/2131482222347882591">Post</a> · <a href="https://video.twimg.com/amplify_video/2131482020492824576/vid/avc1/480x360/GBvj_0tHubi0HPA7.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="openaidevs-233146"></a>
<a href="https://x.com/OpenAIDevs/status/2131467944186233146"><img src="https://pbs.twimg.com/media/HZR_ejSaEAEOpl9.jpg" width="240" alt="Audio processed directly as tokens"></a>
<br>
<b><a href="https://x.com/OpenAIDevs/status/2131467944186233146">Audio processed directly as tokens</a></b><br>
A 75-second OpenAI Devs demo of the model handling audio directly as tokens, as it does text and images. Demo linked.<br>
<sub>OpenAI Devs 的 75 秒演示，模型像处理文本和图像一样直接把音频当作 token 处理，附演示链接。</sub><br>
<a href="https://x.com/OpenAIDevs">@OpenAIDevs</a>
<br><a href="https://x.com/OpenAIDevs/status/2131467944186233146">Post</a> · <a href="https://openai.com/index/introducing-gpt-6-3-astra">Demo</a> · 2026-12-11
</td>
</tr>
</table>

[All 22](works/official.md)

<a id="community"></a>

## Community & News

Notes and reporting from other people. Showing 9 of 12.

<table>
<tr>
<td width="33%" valign="top">
<a id="topgamerely-090747"></a>
<a href="https://x.com/topgamerely/status/2131538301098090747"><img src="assets/previews/topgamerely-090747.gif" width="240" alt="A clip of xQc reacting to GPT-6.3 Astra"></a>
<br><a href="https://video.twimg.com/ext_tw_video/2131538274065809408/pu/vid/avc1/640x360/sW_wz0Yh0sSrTNUs.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/topgamerely/status/2131538301098090747">A clip of xQc reacting to GPT-6.3 Astra</a></b><br>
A 54-second clip of streamer xQc saying he loaded the model and put the company card to work; it is a reaction, not a work.<br>
<sub>主播 xQc 的 54 秒片段，他说自己已用上这个模型并刷着公司卡；这是反应视频，不是作品。</sub><br>
<a href="https://x.com/topgamerely">@topgamerely</a>
<br><a href="https://x.com/topgamerely/status/2131538301098090747">Post</a> · <a href="https://video.twimg.com/ext_tw_video/2131538274065809408/pu/vid/avc1/640x360/sW_wz0Yh0sSrTNUs.mp4">Video</a> · 2026-12-11
</td>
<td width="33%" valign="top">
<a id="the0129-814148"></a>
<a href="https://x.com/THE0129/status/2131930575191814148"><img src="assets/previews/the0129-814148.gif" width="240" alt="A one-day review of 6.3 Astra with a 2-minute video"></a>
<br><a href="https://video.twimg.com/amplify_video/2131929993831952384/vid/avc1/640x360/DrvEkvWRp1y8Ql6s.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/THE0129/status/2131930575191814148">A one-day review of 6.3 Astra with a 2-minute video</a></b><br>
The author's day-one impressions compared with other subscriptions, plus a clip they say is a two-minute video made on Ultra with very few tokens.<br>
<sub>作者用一天后的感受，并与其他订阅比较，附一段视频；作者说是在 Ultra 下做的 2 分钟视频，用的 token 很少。</sub><br>
<a href="https://x.com/THE0129">@THE0129</a>
<br><a href="https://x.com/THE0129/status/2131930575191814148">Post</a> · <a href="https://video.twimg.com/amplify_video/2131929993831952384/vid/avc1/640x360/DrvEkvWRp1y8Ql6s.mp4">Video</a> · 2026-12-13
</td>
<td width="33%" valign="top">
<a id="ernest-goe-358915"></a>
<a href="https://x.com/ernest_goe/status/2131600379217358915"><img src="assets/previews/ernest-goe-358915.gif" width="240" alt="An Astra review run in Medium mode"></a>
<br><a href="https://video.twimg.com/amplify_video/2131600325471883264/vid/avc1/540x360/WW6NBtZ5zzuF6Mfq.mp4" title="Play the original video"><kbd>▶</kbd></a><br>
<b><a href="https://x.com/ernest_goe/status/2131600379217358915">An Astra review run in Medium mode</a></b><br>
A 16-second test; the author says it took 7 minutes 6 seconds on Medium mode and 7% of the 5-hour quota.<br>
<sub>一段 16 秒测试；作者说在 Medium 模式下用了 7 分 6 秒，占 5 小时额度的 7%。</sub><br>
<a href="https://x.com/ernest_goe">@ernest_goe</a>
<br><a href="https://x.com/ernest_goe/status/2131600379217358915">Post</a> · <a href="https://video.twimg.com/amplify_video/2131600325471883264/vid/avc1/540x360/WW6NBtZ5zzuF6Mfq.mp4">Video</a> · 2026-12-12
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="every-vibe-check-6-3"></a>
<p><em>No still preview</em></p>
<b><a href="https://every.to/vibe-check/gpt-6-3">Every Vibe Check: good, and still not enough</a></b><br>
Every’s day-one review against Claude Opus 5.5 and Fable 5.2 for writing, coding and 3D; the full text is for subscribers, the video is free.<br>
<sub>Every 的首日评测，和 Claude Opus 5.5、Fable 5.2 比写作、编程和 3D；全文要订阅，视频免费。</sub><br>
@Katie Parrott (Every)
<br><a href="https://every.to/vibe-check/gpt-6-3">Post</a>
</td>
<td width="33%" valign="top">
<a id="flavio-copes-deep-dive"></a>
<p><em>No still preview</em></p>
<b><a href="https://flaviocopes.com/gpt-6-3-astra">Flavio Copes: a hands-on deep dive</a></b><br>
Tests next to 6.2: a video and audio bug report, four web designs, four coding tasks with hidden tests, API speed and persistent mode, with request code.<br>
<sub>和 6.2 并排实测：音视频 bug 报告、四个网页设计、四个带隐藏测试的编程题、API 速度和持续模式，附请求代码。</sub><br>
@Flavio Copes
<br><a href="https://flaviocopes.com/gpt-6-3-astra">Post</a>
</td>
<td width="33%" valign="top">
<a id="how-i-ai-claire-vo"></a>
<p><em>No still preview</em></p>
<b><a href="https://www.lennysnewsletter.com/p/i-hated-gpt-62-gpt-63-astra-changed">How I AI: 72 hours with GPT‑6.3 Astra</a></b><br>
An episode and write-up from early access, including a 12-hour Persistent-mode run with 70 subagents that removed close to 250,000 lines of code.<br>
<sub>早期测试的节目和文章，其中有一次 12 小时的持续模式运行：70 个子 Agent，删掉了近 25 万行代码。</sub><br>
@Claire Vo (How I AI)
<br><a href="https://www.lennysnewsletter.com/p/i-hated-gpt-62-gpt-63-astra-changed">Post</a>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a id="latent-space-roundup"></a>
<p><em>No still preview</em></p>
<b><a href="https://latent.space/p/ainews-template-substack-style-c0d3c3f9f64c1b07">Latent Space: the launch-day roundup</a></b><br>
A long roundup that keeps OpenAI’s claims, independent evals, hands-on reviews and critical takes apart, with a link for each.<br>
<sub>一篇长综述，把 OpenAI 的说法、第三方评测、上手评测和批评意见分开列，每条都附链接。</sub><br>
@swyx (Latent Space)
<br><a href="https://latent.space/p/ainews-template-substack-style-c0d3c3f9f64c1b07">Post</a>
</td>
<td width="33%" valign="top">
<a id="matt-shumer-review"></a>
<p><em>No still preview</em></p>
<b><a href="https://somethingbig.ai/gpt-6-3-review">Matt Shumer: a review after a week of early access</a></b><br>
A long review with demos; it praises coding and 3D, and lists weak spots: stopping early, narrowing hard problems, and weak writing for other readers.<br>
<sub>附 demo 的长评；夸了编程和 3D，也列了短板：容易提前收工、把难题做窄、替别人写东西写得一般。</sub><br>
@Matt Shumer
<br><a href="https://somethingbig.ai/gpt-6-3-review">Post</a>
</td>
<td width="33%" valign="top">
<a id="matthew-berman-early-notes"></a>
<p><em>No still preview</em></p>
<b><a href="https://x.com/MatthewBerman/status/2131467187487752305">Matthew Berman: notes from early access</a></b><br>
Short notes: a better personality than 6.2, willing to push back, strong at optimization and 3D, and sometimes too eager with unrelated local files.<br>
<sub>简短笔记：性格比 6.2 好、会反驳、擅长优化和 3D，但有时会对无关的本地文件太主动。</sub><br>
@Matthew Berman
<br><a href="https://x.com/MatthewBerman/status/2131467187487752305">Post</a>
</td>
</tr>
</table>

[All 12](works/community.md)

<a id="api"></a>

## How to use GPT-6.3 Astra via API

Official calls go to `https://api.openai.com/v1`. OpenAI recommends the [Responses API](https://developers.openai.com/api/reference/resources/responses/methods/create) for new projects. [Chat Completions](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create) still works and is the shape most OpenAI-compatible gateways implement. The official model id is `gpt-6.3-astra`.

Put the key in `OPENAI_API_KEY`. Do not commit keys.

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

The package is [openai-python](https://github.com/openai/openai-python).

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

The package is [openai-node](https://github.com/openai/openai-node). This sample is ESM (`"type": "module"` in `package.json`, or an `.mjs` file).

### Chat Completions

Same model, `messages` instead of `input`. The assistant text is `choices[0].message.content`.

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

### Persistent reasoning

[Persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning) is beta in the Responses API, and the guide says the API may change. Set `reasoning.experimental.persistent.deadline` to `"24h"` (the only value the guide lists), include the hosted `clock` tool, and do not set a reasoning effort. You cannot combine the two in one request. The guide's long-running examples also set `background` to true.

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

### OpenAI-compatible aggregator

You can also use an OpenAI-compatible aggregator such as [APIPod](https://www.apipod.ai) (model `codex/gpt-6.3-astra`, about 20% of official pricing). Keep the official endpoint as the default. This only swaps the base URL, the key, and the model id, and it uses Chat Completions because that is the widely implemented shape.

The API host is `https://api.apipod.ai`. The OpenAI SDK appends `/chat/completions` itself, so `base_url` / `baseURL` is `https://api.apipod.ai/v1`. curl calls `https://api.apipod.ai/v1/chat/completions`. Send the key as `Authorization: Bearer` ([authentication](https://docs.apipod.ai/authentication)).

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

## Contributing

Open a pull request, or use the issue forms (submit a work, report a broken link). Read [CONTRIBUTING.md](CONTRIBUTING.md) first. [简体中文](CONTRIBUTING.zh-CN.md).

The pages you read are generated. Add a work with `python3 scripts/add_entry.py`, which updates [data/works.jsonl](data/works.jsonl) and rebuilds this file, [README.zh-CN.md](README.zh-CN.md), and the pages under [works/](works/). Do not edit the generated lists by hand.

<a id="license"></a>

## License

[CC0 1.0 Universal](LICENSE). The list text is dedicated to the public domain. Works, prompts, images, and video linked from here stay with their authors. To the extent possible under law, the maintainers have waived all copyright and related rights to the curation in this repository. See also the [CC0 summary](https://creativecommons.org/publicdomain/zero/1.0/).
