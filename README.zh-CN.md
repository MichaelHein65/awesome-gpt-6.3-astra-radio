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

提示词链接可以不写。有预览图或 GIF 时，放在下一行，而且必须是作者自己的地址。本仓库不转存图片和视频。完整规则见 [CONTRIBUTING.zh-CN.md](CONTRIBUTING.zh-CN.md)。

<a id="showcase"></a>

## 作品

能打开或能观看的作品。下面每个分类先列一批，完整列表在单独的页面。

<a id="websites-ui"></a>

### 网站与界面

网页、界面和前端。 这里先列 8 条，共 84 条。

- [玻璃质感的深色模式开关](https://x.com/matteodotsui/status/2131776178218561556) by [@matteodotsui](https://x.com/matteodotsui) — 一个玻璃质感的深色模式切换开关，配有过渡动效，10 秒演示视频，作者用 GPT-6.3 Astra 做成。 (2026-12-12)

  ![玻璃质感的深色模式开关](https://pbs.twimg.com/amplify_video_thumb/2131776092750913537/img/KqrX59CMlfsy_rso.jpg)

- [一次生成重建的 Airbnb iOS 应用](https://x.com/Jaytel/status/2131793906920738907) by [@Jaytel](https://x.com/Jaytel) — 一段 39 秒的演示，Airbnb iOS 应用被重建；作者说是 Persistent 模式一次生成、46 分钟、没开快速模式。 (2026-12-12)

  ![一次生成重建的 Airbnb iOS 应用](https://pbs.twimg.com/amplify_video_thumb/2131793141233487873/img/ZpT9Y-3KlpbMRQWT.jpg)

- [630 种可复用的 C++ 视频风格](https://x.com/petergostev/status/2131482853779349679) by [@petergostev](https://x.com/petergostev) — 一段 43 秒的介绍，网站和代码仓库里有 630 种可复用的风格，用来用 C++ 做视频，可让代理直接读取仓库。 (2026-12-11) [演示](https://github.com/petergpt/cpp-3d-styles)

  ![630 种可复用的 C++ 视频风格](https://pbs.twimg.com/amplify_video_thumb/2131482538837188608/img/2H28R9URomBsgi-8.jpg)

- [不用外部素材的 15 秒动效视频](https://x.com/notjazii/status/2131490904997515461) by [@notjazii](https://x.com/notjazii) — 一段动效设计视频；作者说 xhigh 档约 15 分钟、API 花费 4.36 美元，没用外部素材或图像生成。 (2026-12-11) [预览](https://pbs.twimg.com/amplify_video_thumb/2131489280434585601/img/-drQeAE_QWcFWnqt.jpg)

- [气垫船原理讲解网站及演示视频](https://x.com/amirhossein693/status/2131840301811548196) by [@amirhossein693](https://x.com/amirhossein693) — 一段 64 秒的演示，讲气垫船及其原理的网站，由五行提示做成，并生成竖版和横版演示视频。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131839753582518273/img/MIcCTcTfpVdqLVsU.jpg)

- [豪华地产主视觉概念](https://x.com/HamidoAI1/status/2132042244148384153) by [@HamidoAI1](https://x.com/HamidoAI1) — 一段 20 秒的豪华地产主视觉概念，作者说不需要摄制组、渲染农场或前端开发周期。 (2026-12-13) [预览](https://pbs.twimg.com/amplify_video_thumb/2132042091123322880/img/4T4S1FwNkUtdxFpx.jpg)

- [可探索 IMAX 影厅的网站](https://x.com/IMAX_cinema/status/2131909783947280497) by [@IMAX_cinema](https://x.com/IMAX_cinema) — 一段 17 秒演示，一个可探索 IMAX 影厅内部的网站，附演示链接。 (2026-12-13) [演示](https://imax-seat-view-jp.spicyadage9.chatgpt.site/) [预览](https://pbs.twimg.com/amplify_video_thumb/2131908736780529664/img/9LhmhscGimGpWGgr.jpg)

- [用 Motion 环境测试视觉设计](https://x.com/_adishj/status/2131587424883212452) by [@_adishj](https://x.com/_adishj) — 一段 14 秒设计作品，在 motion_so 环境里一句提示生成；作者说 Astra 在视觉设计上超过 Opus 5.5。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131587368947982336/img/FYV77pHFLVJJGJK-.jpg)

[全部 84 条](works/websites-ui.zh-CN.md)

<a id="games"></a>

### 游戏

游戏和可玩的交互。 这里先列 8 条，共 343 条。

- [一句话做出的拆楼游戏](https://x.com/mattshumer_/status/2131474253505573013) by [@mattshumer_](https://x.com/mattshumer_) — 在浏览器里砸楼、看楼一块块塌下来的小游戏。作者说是 GPT-6.3 Astra 一次做成的，可以直接玩。 (2026-12-11) [演示](https://www.spawn.co/@mattshumer/aftershock)

  ![一句话做出的拆楼游戏](https://pbs.twimg.com/amplify_video_thumb/2131474037519921152/img/wh2qEhDb9W9OmStM.jpg)

- [Sunwind，单个 HTML 文件里的 3D 世界](https://x.com/TokenGremlin/status/2131553197080576035) by [@TokenGremlin](https://x.com/TokenGremlin) — Sunwind 是一个 3D 游戏世界，视频时长 51 秒；作者说耗时 1 小时 11 分钟。 (2026-12-12)

  ![Sunwind，单个 HTML 文件里的 3D 世界](https://pbs.twimg.com/amplify_video_thumb/2131553070819446785/img/o0dI1g4WJSqz8Q2_.jpg)

- [Slopwater：能在浏览器里玩的水下探索游戏](https://x.com/theo/status/2131472985521607127) by [@theo](https://x.com/theo) — 一个在海底探索的 3D 游戏，作者拿它当自己之前「Fishslop」模型测试的升级版。浏览器里就能玩。 (2026-12-11) [演示](https://games.tslop.org/slopwater)

  ![Slopwater：能在浏览器里玩的水下探索游戏](https://pbs.twimg.com/amplify_video_thumb/2131472570616872960/img/RR8bFsgGu0tM-SBu.jpg)

- [用 80 个 Blender 模型做的网页游戏](https://x.com/TokenGremlin/status/2131546330287784256) by [@TokenGremlin](https://x.com/TokenGremlin) — 浏览器里的 Three.js 游戏，80 个模型由 Blender 里的 Python 脚本生成；作者说耗时 50 分钟、用掉 Pro 额度 2%，可试玩。 (2026-12-12) [演示](https://blackrain-last-district-7gz.tokengremlin.chatgpt.site/) [预览](https://pbs.twimg.com/amplify_video_thumb/2131546136460537856/img/5adVTRQ3ozlDhAUa.jpg)

- [开放世界赛车游戏变成赛博朋克城市](https://x.com/TokenGremlin/status/2132062028676112460) by [@TokenGremlin](https://x.com/TokenGremlin) — 用 Blender、Three.js 和 WebGPU 做的赛车游戏；作者说只用两句提示、耗时 1 小时 2 分钟、占 Pro 额度 3.6%。 (2026-12-13) [预览](https://pbs.twimg.com/amplify_video_thumb/2132060914308296704/img/q8YVMCaWcyeIChzf.jpg)

- [一句提示词、做了 24 小时的赛车游戏](https://x.com/skirano/status/2131468244158726622) by [@skirano](https://x.com/skirano) — 一个叫 LINEA GT 的 3D 赛车游戏：有车库，赛道从雪地、峡谷到夜晚城市，有雨天、驾驶舱视角和进站。 (2026-12-11) [预览](https://pbs.twimg.com/amplify_video_thumb/2131466621113769984/img/q5mB70q-CNTTHPx4.jpg)

- [写实风格的未来版 GTA 式游戏](https://x.com/FrenchRapUS/status/2131824202516947186) by [@FrenchRapUS](https://x.com/FrenchRapUS) — 一款写实风格、类似未来版 GTA 的游戏，78 秒视频展示。帖子说它用 GPT-6.3 Astra 在 12 小时内做成。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131823855551262720/img/agbC0Cy-gTEFVY40.jpg)

- [Three.js 做的黑暗奇幻 RPG](https://x.com/TokenGremlin/status/2131539183445446770) by [@TokenGremlin](https://x.com/TokenGremlin) — 黑暗奇幻 RPG，有哥特大教堂、积水庭院、巨像和披斗篷的铠甲骑士；用 Three.js 做成，部分素材来自 Blender。 (2026-12-11) [预览](https://pbs.twimg.com/amplify_video_thumb/2131538704523042816/img/Yz7mzJEdNgimceCj.jpg)

[全部 343 条](works/games.zh-CN.md)

<a id="3d-webgl"></a>

### 3D 与 WebGL

三维场景、WebGL 和空间作品。 这里先列 8 条，共 557 条。

- [12 小时做成的 Unreal、fal、Blender 预览](https://x.com/xikhar/status/2131710174582960467) by [@xikhar](https://x.com/xikhar) — 一段 84 秒的视频，用 Unreal Engine、fal 和 Blender 做成，作者说花了 12 小时，帖子没说具体内容。 (2026-12-12)

  ![12 小时做成的 Unreal、fal、Blender 预览](https://pbs.twimg.com/amplify_video_thumb/2131709398519336960/img/51x6o_nHbwnjgIw5.jpg)

- [6.3 Astra 在 Blender 里复原旧金山苏特罗浴场](https://x.com/sharifshameem/status/2131470229683548483) by [@sharifshameem](https://x.com/sharifshameem) — 1966 年毁于大火的旧金山苏特罗浴场，在 Blender 里重新搭起来，做成一支 60 秒的 4K 漫游镜头。 (2026-12-11)

  ![6.3 Astra 在 Blender 里复原旧金山苏特罗浴场](https://pbs.twimg.com/amplify_video_thumb/2131468268355637248/img/okEkGGGRp1eaJiaX.jpg)

- [Afterlight：浏览器里的全局光照演示](https://x.com/Dimillian/status/2131676819099361417) by [@Dimillian](https://x.com/Dimillian) — 一个能在浏览器里直接打开的实时全局光照演示，作者说它最初是一个从零写起的全局光照项目。 (2026-12-12)

  ![Afterlight：浏览器里的全局光照演示](https://pbs.twimg.com/amplify_video_thumb/2131676259318939648/img/QWalpnq3MUB8JRuK.jpg)

- [用 Three.js 搭的东京车站月台](https://x.com/norio/status/2131707015533871262) by [@norio](https://x.com/norio) — 用 Three.js 搭出的东京车站月台场景。作者说开 max 档、第一条指令下去不到 40 分钟就一次做成，连演示视频都备好了。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131705034618687488/img/QBH0ZxNgX7XSuPoT.jpg)

- [Garden House：户型图变 3D 房子](https://x.com/adrianabelarde/status/2131606865507414464) by [@adrianabelarde](https://x.com/adrianabelarde) — 一段 42 秒的演示：Garden House 的平面户型图展开成一栋立体房屋。作者说是一次做成的。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131606757634183168/img/Blx9eGFVXOJ57AAg.jpg)

- [圣家堂 144 年建造过程延时影像](https://x.com/krishnerkar/status/2131877531280347304) by [@krishnerkar](https://x.com/krishnerkar) — 在 Blender 里建模的 2 分钟延时影像，重现圣家堂 144 年的建造。作者说只给了一个提示词，模型跑了 20 小时搜集档案和图纸。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131872402816765952/img/Xe0SxlHfebtWsjdg.jpg)

- [Unreal、Blender、fal 合做的场景](https://x.com/kevin_t_ngo/status/2132139799821820360) by [@kevin_t_ngo](https://x.com/kevin_t_ngo) — 一段 130 秒的作品，用 Unreal Engine、Blender 和 fal 制作，作者说花了 18 小时。 (2026-12-13) [预览](https://pbs.twimg.com/amplify_video_thumb/2132138580537692160/img/BKkrNxCEnRiDYblZ.jpg)

- [《清明上河图》里的世界](https://x.com/Khazix0918/status/2131535183144996911) by [@Khazix0918](https://x.com/Khazix0918) — 把名画《清明上河图》做成一个完整的世界，用 60 秒视频展示，作者说 GPT-6.3 Astra 花了 3 小时。 (2026-12-11) [预览](https://pbs.twimg.com/amplify_video_thumb/2131534807645696000/img/OBXStcrNXHPA3BnB.jpg)

[全部 557 条](works/3d-webgl.zh-CN.md)

<a id="animation-video"></a>

### 动画与视频

动画、影像和带声音的作品。 这里先列 8 条，共 908 条。

- [一按暂停就消失的小狗](https://x.com/Elizaveta_ai/status/2131841074440118479) by [@Elizaveta_ai](https://x.com/Elizaveta_ai) — 一段 14 秒的短片，复刻一个走红的视觉错觉：视频一暂停，画面里的狗就不见了。作者说是 GPT-6.3 Astra 做的。 (2026-12-12)

  ![一按暂停就消失的小狗](https://pbs.twimg.com/amplify_video_thumb/2131841008300101632/img/EgRuwue5uhBOBeKM.jpg)

- [一个进球，拆成带箭头和配音的解说片](https://x.com/TheMoustafa_/status/2131471102853722370) by [@TheMoustafa_](https://x.com/TheMoustafa_) — 作者给模型一段进球视频，问防守哪里出了错。模型给每个球员打分，交回一支 90 秒的解说片，有箭头、球员高亮、配音和钢琴配乐。 (2026-12-11)

  ![一个进球，拆成带箭头和配音的解说片](https://pbs.twimg.com/amplify_video_thumb/2131468514510901248/img/SsBqMYfjz5F1Xj1O.jpg)

- [一段现场演出，做成逐音标注的吉他课](https://x.com/gakonst/status/2131513729556815971) by [@gakonst](https://x.com/gakonst) — 作者让模型拿 Jimi Hendrix 1969 年现场演出的《Little Wing》做一节课：在画面上标注，同时配上同步的指板和六线谱。成品是一支 4 分半的教学视频。 (2026-12-11)

  ![一段现场演出，做成逐音标注的吉他课](https://pbs.twimg.com/amplify_video_thumb/2131513622597890048/img/wU_D1kxWik3LcG82.jpg)

- [「做一支 AI 味最重的视频」](https://x.com/MatthewBerman/status/2131483662709592168) by [@MatthewBerman](https://x.com/MatthewBerman) — 一句提示词做出的 60 秒竖屏视频，作者说没有改动。用什么渲染的，作者没说。 (2026-12-11) [提示词](works/animation-video.zh-CN.md#most-ai-slop-video-6-3) [预览](https://pbs.twimg.com/amplify_video_thumb/2131483325835694080/img/1x9RnV1okX7XhD6d.jpg)

- [用采样重建 Daft Punk《One More Time》](https://x.com/_mnat_/status/2131543256177750305) by [@_mnat_](https://x.com/_mnat_) — 一段 78 秒的视频，用模型在网上找到的采样重建《One More Time》，作者认为这说明它能理解声音和画面。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131542619528556545/img/f26ZYLPuQabJVfuz.jpg)

- [6.3 Astra 在 Blender 里复原水晶宫](https://x.com/Dimillian/status/2131468152685121921) by [@Dimillian](https://x.com/Dimillian) — 1936 年被大火烧毁的伦敦水晶宫，由模型在 Blender 里重新搭起来，做成一支 60 秒的 4K 片子。 (2026-12-11) [预览](https://pbs.twimg.com/amplify_video_thumb/2131286426536792064/img/DxmP4aAt6yYkazbw.jpg)

- [从零复刻 Dialyn 的知名动画](https://x.com/soranoumihime/status/2132034422165942634) by [@soranoumihime](https://x.com/soranoumihime) — 一段 9 秒的动画，复刻 Dialyn 一段有名的作品，作者说是模型从零做出来的。 (2026-12-13) [预览](https://pbs.twimg.com/amplify_video_thumb/2132033642696478720/img/uT21t4AoHeV04-hM.jpg)

- [在浏览器里模拟《Beat It》吉他独奏](https://x.com/_mnat_/status/2131961432640258138) by [@_mnat_](https://x.com/_mnat_) — 在浏览器里实时物理模拟迈克尔·杰克逊《Beat It》的吉他独奏，按 Eddie 的指法弹出。作者说音色是 Astra 从录音室版本反推的。 (2026-12-13) [预览](https://pbs.twimg.com/amplify_video_thumb/2131960696363765760/img/L7ASGfRAW9g9BrVU.jpg)

[全部 908 条](works/animation-video.zh-CN.md)

<a id="dataviz"></a>

### 数据可视化

数据可视化。 这里先列 8 条，共 10 条。

- [由邮件收据和 Instagram 生成的数字衣橱](https://x.com/ashebytes/status/2131582293676335490) by [@ashebytes](https://x.com/ashebytes) — 一段 40 秒的可视化，用 Gmail 收据和 Instagram 把作者的衣橱整理出来，作者说一次生成。 (2026-12-12)

  ![由邮件收据和 Instagram 生成的数字衣橱](https://pbs.twimg.com/amplify_video_thumb/2131581846810959872/img/4TuRzsmqs9GtaxLK.jpg)

- [带战术地图的比赛追踪系统](https://x.com/danicrack18_/status/2131887221187752228) by [@danicrack18_](https://x.com/danicrack18_) — 一段 15 秒演示，作者在做的比赛追踪系统：追踪每名球员、同步战术地图、球轨迹，并可逐帧分析。 (2026-12-12)

  ![带战术地图的比赛追踪系统](https://pbs.twimg.com/amplify_video_thumb/2131883571929300992/img/hLiZNwp32tvT2GlR.jpg)

- [仅凭一张图推演的比特币三个月走势](https://x.com/AntCaveClub/status/2131594432877367301) by [@AntCaveClub](https://x.com/AntCaveClub) — 只给了一张比特币图、没补充数据，模型推演了未来三个月的价格走势；视频 75 秒。 (2026-12-12)

  ![仅凭一张图推演的比特币三个月走势](https://pbs.twimg.com/amplify_video_thumb/2131590459629940736/img/uNXf6DvdNsH2-x2L.jpg)

- [Persistent 模式动画](https://x.com/SadAlbert10/status/2131489734124040660) by [@SadAlbert10](https://x.com/SadAlbert10) — 一段 14 秒的动画，作者称之为 persistent 模式动画，帖子没再说具体内容。 (2026-12-11) [预览](https://pbs.twimg.com/amplify_video_thumb/2131489572886585345/img/ZADHZpIsX6ibplZM.jpg)

- [各家实验室的 AI 进展时间线](https://x.com/bil0090/status/2131852766486126659) by [@bil0090](https://x.com/bil0090) — 一段近三分钟的时间线，对比年初与现在各家实验室、各个模型的 AI 水平。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131852475908943872/img/Y27lVl56FUEC_6Kd.jpg)

- [用 Astra Max 做的议题追踪可视化](https://x.com/_nodelay/status/2131758916178743682) by [@_nodelay](https://x.com/_nodelay) — 一段 59 秒的议题追踪（issue tracker）可视化，作者说用 Astra Max 档做成。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131758776730685440/img/5k0s4HmJSzNC_wAy.jpg)

- [乐谱可视化](https://x.com/rvm0n_/status/2131885467742453979) by [@rvm0n_](https://x.com/rvm0n_) — 一段 65 秒的乐谱可视化，用 GPT-6.3 Astra 制作，帖子没有其他说明。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131883250029064194/img/Tu639NPt6HRmg_8a.jpg)

- [更有趣的散点图](https://x.com/zswang24/status/2131504274060480616) by [@zswang24](https://x.com/zswang24) — 一段 22 秒片段，作者让 Astra 把自己的散点图做得更有趣一点。 (2026-12-11) [预览](https://pbs.twimg.com/amplify_video_thumb/2131502862706581504/img/zDCuZsA6sUzkNEoz.jpg)

[全部 10 条](works/dataviz.zh-CN.md)

<a id="agents-automation"></a>

### 智能体与自动化

智能体和自动化流程。 这里先列 8 条，共 98 条。

- [用 ESP32 的 wifi 信号检测移动](https://x.com/josegarciaor/status/2132056423597322548) by [@josegarciaor](https://x.com/josegarciaor) — 一段 16 秒测试，用家里几块 ESP32 通过 wifi 信号检测移动，没有摄像头或其他传感器。 (2026-12-13) [预览](https://pbs.twimg.com/amplify_video_thumb/2132055493120004096/img/2ej_jX1iWhsed1Xj.jpg)

- [自动制作长视频 YouTube 的流程](https://x.com/DamianoNotes/status/2131809442039505022) by [@DamianoNotes](https://x.com/DamianoNotes) — 一段 72 秒的视频，作者说从构思到制作全由模型完成、没有参考，并附上相关技能和提示词的流程，带演示链接。 (2026-12-12) [演示](https://damkit.pages.dev/) [预览](https://pbs.twimg.com/amplify_video_thumb/2131809288569921536/img/GC22Maw0UdAxvtKm.jpg)

- [物理工程能力的说法与一段短片](https://x.com/adamdotnew/status/2131552297465581998) by [@adamdotnew](https://x.com/adamdotnew) — 一段 17 秒的视频，作者称 GPT-6.3 Astra 在物理工程上最强；帖子没说视频内容。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131550707866275840/img/5ad7CAcINVBVuBZL.jpg)

- [算出百叶窗该放下多少](https://x.com/_hansonw/status/2131932917278654816) by [@_hansonw](https://x.com/_hansonw) — 一段 17 秒演示，给模型一个地址、房间的 LiDAR 扫描和七张照片，让它算出百叶窗该放下多少。 (2026-12-13) [预览](https://pbs.twimg.com/amplify_video_thumb/2131931866307670016/img/4KLEHLOe62EyEHCc.jpg)

- [通过 MCP 在 DaVinci Resolve 里剪辑](https://x.com/ForwardEditor/status/2131506886113427584) by [@ForwardEditor](https://x.com/ForwardEditor) — 一段 44 秒演示，模型通过 MCP 在 DaVinci Resolve 中操作。 (2026-12-11) [预览](https://pbs.twimg.com/amplify_video_thumb/2131506281412210688/img/rWdPLI4Fqe1zgG7K.jpg)

- [三行提示在 Persistent 模式下的成果](https://x.com/he__ta/status/2131735951580033167) by [@he__ta](https://x.com/he__ta) — 一段 57 秒的成果；作者说是 Persistent 模式一次生成，提示只有三行，帖子没说具体内容。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131735570334502912/img/uubpmdh6M4sPiJ1M.jpg)

- [通过 MCP 操作 DaVinci Resolve](https://x.com/eback_4u/status/2131640071124365748) by [@eback_4u](https://x.com/eback_4u) — 一段 30 秒演示，模型通过 MCP 自己操作 DaVinci Resolve。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131639715715760128/img/y1-3wQG1PrKBi_sT.jpg)

- [一句话复刻的 3D 地图频道](https://x.com/finnardley/status/2131856696058560600) by [@finnardley](https://x.com/finnardley) — 一段 61 秒视频，复刻某个大型 3D 地图频道；作者说一句提示、视频生成花费 0 美元，并附免费工作流和技能，带演示链接。 (2026-12-12) [演示](https://finnardley.com/kitss) [预览](https://pbs.twimg.com/amplify_video_thumb/2131854536306200576/img/QwG1UBhb6dlrgblx.jpg)

[全部 98 条](works/agents-automation.zh-CN.md)

<a id="creative-coding"></a>

### 创意编程

创意编程，以及没有更窄分类的代码作品。 这里先列 8 条，共 451 条。

- [拿模型当测谎仪的一次尝试](https://x.com/aimikoda/status/2131560823101546625) by [@aimikoda](https://x.com/aimikoda) — 一段 82 秒的视频，作者尝试让 GPT-6.3 Astra 充当测谎仪，帖子没说具体做法和结果。 (2026-12-12)

  ![拿模型当测谎仪的一次尝试](https://pbs.twimg.com/amplify_video_thumb/2131560308162383873/img/2lxWtyg69QfuW1SP.jpg)

- [Theo 谈 GPT-6.3 Astra 的长视频](https://x.com/theo/status/2131469258349818179) by [@theo](https://x.com/theo) — Theo 发布的约 23 分钟视频，帖子称它是有史以来最好的模型，内容是对模型的评价，不是单个作品。 (2026-12-11)

  ![Theo 谈 GPT-6.3 Astra 的长视频](https://pbs.twimg.com/amplify_video_thumb/2131468711362252800/img/AhKN3kf-1N7TLcn4.jpg)

- [ARM 汇编写的 64KiB demo](https://x.com/0x00B1/status/2131492760255369600) by [@0x00B1](https://x.com/0x00B1) — 一段塞进 64KiB 的 demoscene 风格视听作品，全部用 ARM 汇编写成，跑在 M5 上。作者说模型一次就写成了。 (2026-12-11)

  ![ARM 汇编写的 64KiB demo](https://pbs.twimg.com/amplify_video_thumb/2131492364266934272/img/-S3Tl_9X2rtIkWKh.jpg)

- [科幻世界、飞船和地牢游戏，素材全部从零做](https://x.com/davis7/status/2131482130106773628) by [@davis7](https://x.com/davis7) — 一串 7 条的帖子。开头是一支 172 秒的 4K 科幻概念片，后面有飞船穿过机库的镜头、支持三人联机的第一人称地牢，等等。 (2026-12-11) [预览](https://pbs.twimg.com/amplify_video_thumb/2131474850430803968/img/xU4ScYseW2Dnz86M.jpg)

- [庆祝 GPT-6.3 发布的短片](https://x.com/ydmdv/status/2131747260471922905) by [@ydmdv](https://x.com/ydmdv) — 作者某天早上用 Codex 做的 27 秒视频，用来庆祝 GPT-6.3 发布，帖子没说内容。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131746980464357377/img/4woa5MNpbyK6iH0f.jpg)

- [作者看不懂其厉害之处的 36 秒视频](https://x.com/soyukke_game/status/2131515043137368373) by [@soyukke_game](https://x.com/soyukke_game) — 一段 36 秒视频；日语帖子只是笑着感叹，没说内容。 (2026-12-11) [预览](https://pbs.twimg.com/amplify_video_thumb/2131514962858409984/img/-7AGsIu88ShVlo-b.jpg)

- [纯 C++ 写出的 Craig Federighi](https://x.com/petergostev/status/2131487507871322476) by [@petergostev](https://x.com/petergostev) — 一段 18 秒的片段，Craig Federighi 的形象完全用 C++ 代码做成，是作者第二次尝试这个题材。 (2026-12-11) [预览](https://pbs.twimg.com/amplify_video_thumb/2131487348881809411/img/M7SSjOCf_Bk0um6c.jpg)

- [一笔笔画出的超级赛亚人 3 悟空](https://x.com/teKa088/status/2131741919051137442) by [@teKa088](https://x.com/teKa088) — 一段约 1 分钟的视频，完整展示超级赛亚人 3 形态悟空的绘制过程。作者说提示词很简单，5 分钟就完成了。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131740989156929536/img/0JKbU8DydBYkcuZy.jpg)

[全部 451 条](works/creative-coding.zh-CN.md)

<a id="use-cases"></a>

## 使用场景

用这个模型讲清楚一件事：讲解、模拟、课程。 这里先列 8 条，共 44 条。

- [在高难度放射影像上的测试](https://x.com/elietoubiana/status/2131530157823594789) by [@elietoubiana](https://x.com/elietoubiana) — 一段 12 秒片段，作者拿最难的一组放射影像测试模型，帖子没给出结果。 (2026-12-11) [预览](https://pbs.twimg.com/amplify_video_thumb/2131530101099773952/img/pF2p7S7xNnwMOQXV.jpg)

- [免疫细胞信号传导模拟器](https://x.com/DeryaTR_/status/2131507984966504682) by [@DeryaTR_](https://x.com/DeryaTR_) — 一段 2 分钟的免疫细胞信号传导模拟器演示；作者认为这是迄今最复杂的同类模拟器。 (2026-12-11) [预览](https://pbs.twimg.com/amplify_video_thumb/2131507766837530624/img/yU1vZXQi-b-nWIjz.jpg)

- [Blender 里的台积电晶圆厂内景](https://x.com/0interestrates/status/2131570192144908325) by [@0interestrates](https://x.com/0interestrates) — 一段两分半钟的 Blender 漫游，带你进入台积电晶圆厂，作者想借此了解芯片怎么造。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131564212166262784/img/x_guOdoSBnRw7fS8.jpg)

- [测试视觉理解并讲解全过程](https://x.com/rileybrown/status/2132117315500249128) by [@rileybrown](https://x.com/rileybrown) — 一段 6 分钟视频，作者测试模型的视觉理解，再让它解释自己是怎么做到的。 (2026-12-13) [预览](https://pbs.twimg.com/amplify_video_thumb/2132117232553537536/img/pAZjGrHNrfLd2N84.jpg)

- [拆解舞蹈走位并生成练习可视化](https://x.com/khajochi/status/2131963981061669166) by [@khajochi](https://x.com/khajochi) — 一段 44 秒的视频，模型拆解一段舞蹈的走位，并生成可跟着练习的可视化画面。 (2026-12-13) [预览](https://pbs.twimg.com/amplify_video_thumb/2131962438090407936/img/FrK-ebAQEG9eENv4.jpg)

- [对比视频中的谱面与实际演奏](https://x.com/zubububu/status/2132004146098385295) by [@zubububu](https://x.com/zubububu) — 一段 18 秒的页面，模型根据要求把视频里的谱面和实际操作做对比，并显示差异。 (2026-12-13) [提示词](works/use-cases.zh-CN.md#zubububu-385295) [预览](https://pbs.twimg.com/amplify_video_thumb/2132004019027759104/img/98V7iOpmcrLscWK-.jpg)

- [2021 阿布扎比最后两圈拆解](https://x.com/vincenzolandino/status/2131914711684018509) by [@vincenzolandino](https://x.com/vincenzolandino) — 一段 139 秒视频，模型拆解 2021 年阿布扎比大奖赛的最后两圈，帖子没有更多说明。 (2026-12-13) [预览](https://pbs.twimg.com/amplify_video_thumb/2131914625197256704/img/1tl2m62s1RPTJFbr.jpg)

- [讲解充电电钻原理的 HTML 页面](https://x.com/ali_nojoumi/status/2131749091768189081) by [@ali_nojoumi](https://x.com/ali_nojoumi) — 一段 64 秒的演示，模型应要求生成一个 HTML 文件，概括讲解充电电钻的工作原理。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131745669085827072/img/jd-6__m40G1hwz7K.jpg)

[全部 44 条](works/use-cases.zh-CN.md)

<a id="prompts"></a>

## 提示词

带有公开提示词的条目。它们同时出现在各自的主题分类里。 这里先列 8 条，共 225 条。

- [「做一支 AI 味最重的视频」](https://x.com/MatthewBerman/status/2131483662709592168) by [@MatthewBerman](https://x.com/MatthewBerman) — 一句提示词做出的 60 秒竖屏视频，作者说没有改动。用什么渲染的，作者没说。 (2026-12-11) [提示词](works/prompts.zh-CN.md#most-ai-slop-video-6-3) [预览](https://pbs.twimg.com/amplify_video_thumb/2131483325835694080/img/1x9RnV1okX7XhD6d.jpg)

- [看演奏视频写出 TAB 谱](https://x.com/TacKn79/status/2131744659064172714) by [@TacKn79](https://x.com/TacKn79) — 作者把另一条帖子里的视频发给模型，只说了句“做个 TAB 谱”，84 秒视频展示它写出的谱子，用的是 ChatGPT Plus。 (2026-12-12) [提示词](works/prompts.zh-CN.md#tackn79-172714) [预览](https://pbs.twimg.com/amplify_video_thumb/2131744611022630912/img/pZKK7-60CxAEfjEW.jpg)

- [Three.js 海盗船炮战游戏](https://x.com/akakuma0219/status/2131561938668945746) by [@akakuma0219](https://x.com/akakuma0219) — 一款海盗船互相开炮的 Three.js 游戏，来自一句话需求。作者说 20 分钟做成，只用代码，没用 Blender。 (2026-12-12) [提示词](works/prompts.zh-CN.md#akakuma0219-945746) [预览](https://pbs.twimg.com/amplify_video_thumb/2131561086994497536/img/zKp-h-R_0_nFpOG4.jpg)

- [周杰伦《稻香》完整 MV](https://x.com/LanzhiAI/status/2131782281404506400) by [@LanzhiAI](https://x.com/LanzhiAI) — 一句话生成的周杰伦《稻香》完整 MV，3 分 43 秒、1080p。作者说用时 13 分 31 秒，自己下载音频，按节拍剪成 61 个镜头。 (2026-12-12) [提示词](works/prompts.zh-CN.md#lanzhiai-506400) [预览](https://pbs.twimg.com/amplify_video_thumb/2131781736946077696/img/JxpjMruHuZ2RuxIO.jpg)

- [33 分钟做成的全局光照 Three.js 场景](https://x.com/norio/status/2132064425373016086) by [@norio](https://x.com/norio) — 带 HDR 全局光照的 Three.js 场景；作者说用 Max 档、33 分钟完成，飞机和乌鸦是后加的，并附上提示词。 (2026-12-13) [提示词](works/prompts.zh-CN.md#norio-016086) [预览](https://pbs.twimg.com/amplify_video_thumb/2132063135528067072/img/3A7yzac1Gmggk3lf.jpg)

- [Cloud Lab：可切开穿行的 WebGL 云](https://x.com/OdinLovis/status/2131825651758125216) by [@OdinLovis](https://x.com/OdinLovis) — 基于云层散射光线研究做成的 WebGL 库，可以实时切开云、移动太阳并穿过缺口，附代码和演示。 (2026-12-12) [提示词](works/prompts.zh-CN.md#odinlovis-125216) [演示](https://github.com/lovisdotio/cloud-lab) [预览](https://pbs.twimg.com/amplify_video_thumb/2131825545273057280/img/Ms3snE8pKnM5cmEe.jpg)

- [26 分钟做成的 Higgsfield 发布片](https://x.com/baran__robin/status/2131546810984603878) by [@baran__robin](https://x.com/baran__robin) — 一支 30 秒的 Higgsfield 发布视频，来自一句提示词；作者说用了 26 分钟。 (2026-12-12) [提示词](works/prompts.zh-CN.md#baran-robin-603878) [预览](https://pbs.twimg.com/amplify_video_thumb/2131544282443988992/img/xtZHfYhs--CMTDQw.jpg)

- [法拉利 458 Italia V8 发动机装配视频](https://x.com/Melothemyth777/status/2131670599596650608) by [@Melothemyth777](https://x.com/Melothemyth777) — 一段 90 秒视频，从组装 458 Italia 的 V8 发动机开始；作者说一句提示、ultra 档跑了 2 小时 11 分钟。 (2026-12-12) [提示词](works/prompts.zh-CN.md#melothemyth777-650608) [预览](https://pbs.twimg.com/amplify_video_thumb/2131670207110217728/img/D7K3rvPZM5h0lOq2.jpg)

[全部 225 条](works/prompts.zh-CN.md)

<a id="tutorials"></a>

## 教程与指南

教程、迁移说明和做法笔记。 这里先列 7 条，共 7 条。

- [C++ 3D 风格库：630 种代码视频画风](https://github.com/petergpt/cpp-3d-styles) by @Peter Gostev — 630 种动画风格，每种都有一段 6 秒样片、画风配方和渲染它的 C++ 代码，另附一个「代码转视频」Agent skill。

- [gpt-review：找第二意见的代码审查 skill](https://github.com/davidondrej/skills) by @David Ondrej — 一组 Agent skill；其中 gpt-review 会另起一个 GPT‑6.3 Astra 做独立代码审查，原样返回结果。

- [指挥 GPT‑6.3 Astra 给自己做发布视频](https://x.com/dkundel/status/2131522632688291959) by @Dominik Kundel — 一位 OpenAI 开发者体验工程师的长文：创意简报、HyperFrames 动效库，以及在同一个 Codex 线程里一轮轮给反馈的过程。

- [迁移到 Responses API](https://developers.openai.com/api/docs/guides/migrate-to-responses) by [@OpenAI](https://openai.com) — Chat Completions 如何对应到 Responses。示例使用 gpt-6.3-astra。

- [6.3 官方指南速读，附一段自查提示词](https://x.com/Voxyz_ai/status/2131467351472365956) by @Vox — 把官方迁移指南浓缩成要点（持续模式、音视频、去掉的 Pro 和 Ultrafast 模式），再给一段对照它检查你现有配置的提示词。

- [用 6.3 的听觉练琴](https://x.com/sound4movement/status/2131466762399162531) by @Michael Wall — 早期测试组里一位音乐人的长文：练琴反馈、他自己做的练耳工具，以及根据演奏视频做的手部和钢琴机械 Blender 动画。

- [苏特罗浴场 Blender 场景背后的两句提示词](https://x.com/sharifshameem/status/2131472455046930477) by @Sharif Shameem — 作者讲做法：一句让模型复原建筑，第二句让它一直改到像照片为止。他的 X 简介写着在 OpenAI 工作。

[全部 7 条](works/tutorials.zh-CN.md)

<a id="benchmarks"></a>

## 基准与评测

评测和基准。分数属于原作者或评测方，不是这份清单测的。 这里先列 11 条，共 11 条。

- [Arena：Code Arena WebDev 第一](https://x.com/arena/status/2131473765905363080) by @Arena — 按人们在两个模型作品之间的投票，GPT‑6.3 Astra（Max）在 WebDev 榜上以 1829 分排第一。

- [Artificial Analysis：智能指数结果](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) by [@Artificial Analysis](https://artificialanalysis.ai) — 第三方实测：max 档 64 分，比 Claude Fable 5.2 低 1 分，每个任务约 $6.13，附各项分数，幻觉率比 6.2 高。

- [Bug Hunt Bench](https://github.com/phuryn/bug-hunt-bench) by @phuryn — 两个真实生产仓库里的 105 个 bug；GPT‑6.3 Astra（max）以 64.7 分领先，附每次运行的时间和花费。

- [Blood on the Clocktower 评测](https://github.com/dwarkeshsp/clocktower) by @Dwarkesh Patel — 社交推理桌游评测；发布当天打了 226 局，GPT‑6.3 Astra 排第一。

- [CodeRabbit：用 6.3 做代码审查](https://www.coderabbit.ai/blog/gpt-6-3-astra-code-review) by @CodeRabbit — 在 69 个已知开源 bug 上的审查测试：两次分别抓到 65.2% 和 72.5%，评论准确率从 6.2 的 12.2% 升到 31.5%。

- [NYT Connections 评测](https://github.com/lechmazur/nyt-connections) by @Lech Mazur — 940 道加了干扰词的 NYT Connections 谜题；GPT‑6.3 Astra（high）得分 98.58%。

- [创意写作评测](https://github.com/lechmazur/writing) by @Lech Mazur — 故事必须用上 10 个指定元素；GPT‑6.3 Astra（high）排第一。

- [NAGI Bench：同一提示词，多个模型](https://github.com/nagi-studio/nagi-bench) by @NAGI STUDIO — 同一段提示词交给不同模型和框架，产出可以直接打开对比，其中有 35 次 GPT‑6.3 Astra 在 Codex CLI 里的运行。

- [Pelecanus：各模型做的同一个 3D 场景](https://github.com/niaonao/pelecanus) by @niaonao — 各模型做的 three.js「鹈鹕骑车」场景合集，12 月 12 日加入了 GPT‑6.3 Astra Ultra 和 Max 两版。

- [Vals AI：约 27 项评测结果](https://www.vals.ai/models/openai_gpt-6.3-astra) by [@Vals AI](https://www.vals.ai) — Vals AI 自己跑的结果：Vals 指数 31 个模型里排第一（71.74%），个别项目如税务排名靠后。

- [代码迁移排行榜](https://www.vals.ai/benchmarks/code-migration-v1-1) by [@ValsAI](https://www.vals.ai) — OpenAI 的 GPT-6.3 Astra 发布说明里引用的代码迁移基准。

[全部 11 条](works/benchmarks.zh-CN.md)

<a id="comparisons"></a>

## 对比

同一任务、多个模型的对照。 这里先列 8 条，共 394 条。

- [视频剪辑对比：Astra、GPT-6.2、Opus 5.5](https://x.com/motion_so/status/2131491238235025830) by [@motion_so](https://x.com/motion_so) — 一段 78 秒的对比，三个模型做视频剪辑，都在 Motion 环境里运行。 (2026-12-11)

  ![视频剪辑对比：Astra、GPT-6.2、Opus 5.5](https://pbs.twimg.com/amplify_video_thumb/2131491206672842752/img/YMDZxofVKY9ipvUr.jpg)

- [Astra 与其他顶尖模型的对比](https://x.com/BackplaneWorks/status/2131511128861888772) by [@BackplaneWorks](https://x.com/BackplaneWorks) — 一段 69 秒对比，把 Astra 与包括 Claude Fable 在内的其他领先模型比较，对比页面在 Backplane 里设计。 (2026-12-11)

  ![Astra 与其他顶尖模型的对比](https://pbs.twimg.com/amplify_video_thumb/2131510699100651520/img/MOJ4hHOEI0zF8xRE.jpg)

- [参考视频对比：Astra 对 Opus 5.5](https://x.com/liu8in/status/2131468278065397812) by [@liu8in](https://x.com/liu8in) — 一段 31 秒并排对比，两个模型复现另一账号的参考视频；作者说 Astra 遥遥领先。 (2026-12-11)

  ![参考视频对比：Astra 对 Opus 5.5](https://pbs.twimg.com/amplify_video_thumb/2131468061320581120/img/1249NFca5t2uLJWj.jpg)

- [两小时编程实战：Astra 对 Fable 5.2](https://x.com/kunchenguid/status/2131960149325783486) by [@kunchenguid](https://x.com/kunchenguid) — 一场两小时的连续编程对比，两个模型正面较量，从头到尾在 Cloudflare 上线网站并做一个代理技能。 (2026-12-13) [预览](https://pbs.twimg.com/amplify_video_thumb/2131943939603382272/img/33iIqcEHh6x_nA5T.jpg)

- [早期体验：GPT-6.3 Astra 对 GPT-6.2](https://x.com/emollick/status/2131471744556802165) by [@emollick](https://x.com/emollick) — 一段 38 秒视频，配作者的早期测试感受：Astra 比 GPT-6.2 更好控制，用起来更舒服。 (2026-12-11) [预览](https://pbs.twimg.com/amplify_video_thumb/2131471142825144320/img/evMx2tttBChvf_z0.jpg)

- [木桩雕玩具士兵 · GPT-6.3 Astra 对比 Opus 5.6](https://x.com/N1njaCodex/status/2129369655806713966) by [@N1njaCodex](https://x.com/N1njaCodex) — 同一张参考图、同一个任务，两个模型从一截木桩雕出玩具士兵；GPT-6.3 Astra 用时 15 分钟、花费 5.38 美元，Opus 5.6 用时 21 分钟、花费 7.98 美元 (2026-12-06) [预览](https://video.twimg.com/amplify_video/2129369366990872576/vid/avc1/1080x1504/T0K66Ux7-svzZ6Bw.mp4)

- [圣诞夜红色跑车：Astra 对 Opus 5.6](https://x.com/0chob/status/2130723847787712981) by [@0chob](https://x.com/0chob) — 两个模型用同一提示词：用 Three.js 做 20 秒红色跑车圣诞夜回家；作者认为 Astra 的画面好得多。 (2026-12-09) [提示词](works/comparisons.zh-CN.md#0chob-712981) [预览](https://pbs.twimg.com/amplify_video_thumb/2130687117881647104/img/tavWnTxpIAdtyNSq.jpg)

- [GPT-6.3 Astra 与 Opus 5.6 的实测对比](https://x.com/HHAJIMINB/status/2129348166936039480) by [@HHAJIMINB](https://x.com/HHAJIMINB) — 一段 21 秒的并排对比，作者说 GPT-6.3 Astra 明显领先，但没说明具体任务。 (2026-12-05) [预览](https://pbs.twimg.com/amplify_video_thumb/2129304467287748608/img/l6KtzvZIMWESNkpX.jpg)

[全部 394 条](works/comparisons.zh-CN.md)

<a id="tools"></a>

## 工具与集成

客户端、SDK 和集成。 这里先列 10 条，共 10 条。

- [A Fable of Codexes：Claude 指挥一队 6.3 Codex 工人](https://github.com/jvogan/a-fable-of-codexes) by @jvogan — 一组 Claude Code skill：让 Claude Fable 5.2 拆分任务，派给并行跑 GPT‑6.3 Astra 的 Codex 工人，每次合并前都有审查。

- [antigravity-codex-worker](https://github.com/lbc9168/antigravity-codex-worker) by @lbc9168 — 一个 Antigravity skill：把本地 Codex CLI 当作沙箱里的工人来调用，默认用 GPT‑6.3 Astra、medium 推理强度。

- [ChatGPT](https://chatgpt.com/) by [@OpenAI](https://openai.com) — 发布说明写明，Plus、Pro、Business、Edu、Enterprise 会在这里用上 GPT-6.3 Astra。

- [ChatGPT 里的 Codex](https://chatgpt.com/codex) by [@OpenAI](https://openai.com) — ChatGPT 中的 Codex 产品页。

- [Math-To-Manim：数学动画，附 6.3 部署包](https://github.com/HarleyCoops/Math-To-Manim) by @HarleyCoops — 从文字生成 Manim 数学和物理动画的流水线；GPT‑6.3 Astra 版负责梳理概念、画分镜、检查渲染结果。

- [Codex CLI](https://github.com/openai/codex) by [@OpenAI](https://openai.com) — OpenAI 开源的编程 Agent；0.177.3 版起默认模型就是 GPT‑6.3 Astra。

- [openai-node](https://github.com/openai/openai-node) by [@openai](https://github.com/openai) — API 示例使用的官方 Node.js SDK。

- [openai-python](https://github.com/openai/openai-python) by [@openai](https://github.com/openai) — API 示例使用的官方 Python SDK。

- [agent-demos：6.3 作品的提示词和完整产出](https://github.com/RezAIT00/agent-demos) by @RezAIT00 — 给编程 Agent 的固定提示词，以及各模型的完整产出（HTML、视频、笔记），包括 GPT‑6.3 Astra 做的 Rose Window 和 Lanternfall。

- [Codex CLI 0.177.3](https://github.com/openai/codex/releases/tag/rust-v0.177.3) by [@openai](https://github.com/openai) — 发布说明：GPT-6.3 Astra 成为内置模型目录的默认模型，并列入 Amazon Bedrock 和 Google Vertex AI。 (2026-12-11)

[全部 10 条](works/tools.zh-CN.md)

<a id="official"></a>

## 官方资料

OpenAI 自己的页面。 这里先列 14 条，共 22 条。

- [ChatGPT 更新说明（2026-12-11）](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) by [@OpenAI](https://openai.com) — GPT‑6.3 Astra 在 ChatGPT 里的上线，以及上传音视频文件后的分析。

- [ChatGPT 和 Codex 新功能说明](https://learn.chatgpt.com/docs/whats-new/gpt-63-astra) by [@OpenAI](https://openai.com) — 在 ChatGPT 和 Codex 里哪里选这个模型、音视频分析能做什么、怎么打开持续模式。

- [长时间任务：Codex 的持续模式](https://learn.chatgpt.com/docs/long-running-work) by [@OpenAI](https://openai.com) — 持续模式怎么让模型不用你再发提示就一直朝目标做下去，以及它会多用很多 token 的提醒。

- [API 价格](https://developers.openai.com/api/docs/pricing) by [@OpenAI](https://openai.com) — 处理档位和计费说明。GPT-6.3 Astra 模型页指向这里。

- [音频理解（API 指南）](https://developers.openai.com/api/docs/guides/audio-understanding) by [@OpenAI](https://openai.com) — 把音频直接发给 Responses API，模型不用转写就能分析说话、音乐和环境声；单段最长 20 分钟。

- [GPT‑6.3 Astra 发布文章](https://openai.com/zh-Hans-CN/index/introducing-gpt-6-3-astra) by [@OpenAI](https://openai.com) — OpenAI 的发布文章：哪些地方变强了、原生音视频输入、持续模式、价格，以及 OpenAI 自己的评测表。

- [API 模型页：gpt-6.3-astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra) by [@OpenAI](https://openai.com) — 上下文窗口（105 万 token）、最大输出（12.8 万）、价格（含长上下文档）、支持的接口、工具和限速。

- [持续推理（API 指南）](https://developers.openai.com/api/docs/guides/persistent-reasoning) by [@OpenAI](https://openai.com) — 让模型在一个请求上连续工作最长 24 小时：示例请求里设了截止时间，并用托管的时钟工具。

- [GPT‑6.3 Astra 系统卡](https://deploymentsafety.openai.com/gpt-6-3-astra) by [@OpenAI](https://openai.com) — OpenAI 的安全报告：Preparedness 评级，以及越狱、对齐、音视频安全、提示词注入和幻觉测试。

- [Using GPT‑6.3：迁移和提示词指南](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra) by [@OpenAI](https://openai.com) — OpenAI 开发者指南：新的 API 功能、从 6.2 迁移的步骤（Pro 和 Ultrafast 模式没有了），以及取自 Codex 系统提示词的写法。

- [视频理解（API 指南）](https://developers.openai.com/api/docs/guides/tools-video-understanding) by [@OpenAI](https://openai.com) — video_read 工具让模型自己决定看、听视频的哪些片段。

- [6.3 Astra 自己做的发布片](https://x.com/OpenAI/status/2131466959531442389) by [@OpenAI](https://x.com/OpenAI) — OpenAI 给这个模型做的发布片。OpenAI 说片子是模型自己从头做到尾的。我们没找到公开的制作过程，也不知道人参与了多少。 (2026-12-11) [演示](https://openai.com/index/introducing-gpt-6-3-astra) [预览](https://pbs.twimg.com/media/HZSqUCta8AA8gsE.jpg)

- [GPT-6.3 Astra 官方发布视频](https://x.com/OpenAIDevs/status/2131467777986945381) by [@OpenAIDevs](https://x.com/OpenAIDevs) — OpenAI Devs 发布的 76 秒介绍视频，称 GPT-6.3 Astra 是面向编程、设计和专业工作的新旗舰模型。 (2026-12-11) [预览](https://pbs.twimg.com/media/HZR-9F9bcAADf1_.jpg)

- [ChatGPT 官方的新旧模型对比](https://x.com/ChatGPT/status/2131482018211140040) by [@ChatGPT](https://x.com/ChatGPT) — ChatGPT 官方账号的 49 秒视频，对比 GPT-6.3 Astra 与 GPT-6.2，附演示链接，没说比的是什么任务。 (2026-12-11) [演示](https://openai.com/index/introducing-gpt-6-3-astra) [预览](https://pbs.twimg.com/amplify_video_thumb/2131481596868100097/img/26dhyxruuT2GZR5m.jpg)

[全部 22 条](works/official.zh-CN.md)

<a id="community"></a>

## 社区与动态

别人写的笔记和报道。 这里先列 12 条，共 12 条。

- [Every Vibe Check：好，但还不够](https://every.to/vibe-check/gpt-6-3) by @Katie Parrott (Every) — Every 的首日评测，和 Claude Opus 5.5、Fable 5.2 比写作、编程和 3D；全文要订阅，视频免费。

- [Flavio Copes：上手深度实测](https://flaviocopes.com/gpt-6-3-astra) by @Flavio Copes — 和 6.2 并排实测：音视频 bug 报告、四个网页设计、四个带隐藏测试的编程题、API 速度和持续模式，附请求代码。

- [How I AI：用 GPT‑6.3 Astra 的 72 小时](https://www.lennysnewsletter.com/p/i-hated-gpt-62-gpt-63-astra-changed) by @Claire Vo (How I AI) — 早期测试的节目和文章，其中有一次 12 小时的持续模式运行：70 个子 Agent，删掉了近 25 万行代码。

- [Latent Space：发布日综述](https://latent.space/p/ainews-template-substack-style-c0d3c3f9f64c1b07) by @swyx (Latent Space) — 一篇长综述，把 OpenAI 的说法、第三方评测、上手评测和批评意见分开列，每条都附链接。

- [Matt Shumer：早期测试一周后的评测](https://somethingbig.ai/gpt-6-3-review) by @Matt Shumer — 附 demo 的长评；夸了编程和 3D，也列了短板：容易提前收工、把难题做窄、替别人写东西写得一般。

- [Matthew Berman：早期测试笔记](https://x.com/MatthewBerman/status/2131467187487752305) by @Matthew Berman — 简短笔记：性格比 6.2 好、会反驳、擅长优化和 3D，但有时会对无关的本地文件太主动。

- [Simon Willison 谈 GPT‑6.3 Astra](https://simonwillison.net/2026/Dec/11/gpt-63-astra) by [@Simon Willison](https://github.com/simonw) — 开发者视角的速读：关键 API 信息、video_read 和持续推理在请求里怎么写，以及他的鹈鹕测试在五个推理档位下的结果。

- [The Verge：原生看视频、听声音](https://www.theverge.com/ai-artificial-intelligence/1054987/openai-gpt-6-3-astra) by @Emma Roth (The Verge) — 简短新闻：音视频输入、持续模式、网络安全评级，以及 OpenAI 提到模型有时会做超出要求的事。

- [ChatGPT 与 Codex 更新日志](https://learn.chatgpt.com/docs/changelog) by [@OpenAI](https://openai.com) — 2026 年 12 月 11 日 Codex CLI 0.177.3 的条目写明，GPT-6.3 Astra 是内置目录的默认模型。 (2026-12-11)

- [xQc 谈 GPT-6.3 Astra 的片段](https://x.com/topgamerely/status/2131538301098090747) by [@topgamerely](https://x.com/topgamerely) — 主播 xQc 的 54 秒片段，他说自己已用上这个模型并刷着公司卡；这是反应视频，不是作品。 (2026-12-11) [预览](https://pbs.twimg.com/ext_tw_video_thumb/2131538274065809408/pu/img/UAMv1BpdayyMdx6C.jpg)

- [用一天后的评价与一支 2 分钟视频](https://x.com/THE0129/status/2131930575191814148) by [@THE0129](https://x.com/THE0129) — 作者用一天后的感受，并与其他订阅比较，附一段视频；作者说是在 Ultra 下做的 2 分钟视频，用的 token 很少。 (2026-12-13) [预览](https://pbs.twimg.com/amplify_video_thumb/2131929993831952384/img/xk4EtJ8Z6t0ovIBZ.jpg)

- [Medium 模式下的 Astra 测评](https://x.com/ernest_goe/status/2131600379217358915) by [@ernest_goe](https://x.com/ernest_goe) — 一段 16 秒测试；作者说在 Medium 模式下用了 7 分 6 秒，占 5 小时额度的 7%。 (2026-12-12) [预览](https://pbs.twimg.com/amplify_video_thumb/2131600325471883264/img/vN6QHi8swaqOyBWQ.jpg)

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

**占位。** 2026 年 12 月 15 日核对过：[APIPod 的端点约定](https://docs.apipod.ai/endpoint-conventions)写的是图片和视频任务使用 `https://api.apipod.ai`，稳定路径在 `/v1` 下。OpenAI 原生的同步图片接口在 `/openai/v1`（[图片指南](https://docs.apipod.ai/openai-image-sync)；耗时长的图片请求用 `https://api-sync.apipod.ai`）。这些页面没有写出聊天补全的 base URL，也没有 `codex/gpt-6.3-astra` 这个模型 id 或对应价格。使用前请在自己的 APIPod 账户里确认 base URL、模型 id 和价格。[身份认证](https://docs.apipod.ai/authentication)使用 `Authorization: Bearer`。

```bash
# 占位主机名。docs.apipod.ai 上未核实。使用前请替换。
curl "https://APIPOD_OPENAI_BASE_URL_UNVERIFIED/v1/chat/completions" \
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
    # 占位。换成你在 APIPod 账户里确认过的 base URL。
    base_url="https://APIPOD_OPENAI_BASE_URL_UNVERIFIED/v1",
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
  // 占位。换成你在 APIPod 账户里确认过的 base URL。
  baseURL: "https://APIPOD_OPENAI_BASE_URL_UNVERIFIED/v1",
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
