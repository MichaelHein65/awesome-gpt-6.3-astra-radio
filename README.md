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

The prompt link is optional. A preview image or GIF, when there is one, sits on the next line and must be the author's own URL. This repository does not rehost artwork or video. Rules, and what we will not list: [CONTRIBUTING.md](CONTRIBUTING.md).

<a id="showcase"></a>

## Showcase

Works you can open or watch. Each shelf below shows a short list and links to the full page.

<a id="websites-ui"></a>

### Websites & UI

Sites, interfaces, and front-end work. Showing 8 of 84.

- [A glass dark mode toggle](https://x.com/matteodotsui/status/2131776178218561556) by [@matteodotsui](https://x.com/matteodotsui) — A dark mode switch with a glassy look and animated transition, shown in a 10-second clip; the author made it with GPT-6.3 Astra. (2026-12-12)

  ![A glass dark mode toggle](https://pbs.twimg.com/amplify_video_thumb/2131776092750913537/img/KqrX59CMlfsy_rso.jpg)

- [The Airbnb iOS app rebuilt in one shot](https://x.com/Jaytel/status/2131793906920738907) by [@Jaytel](https://x.com/Jaytel) — A 39-second look at the Airbnb iOS app rebuilt; the author says it was one shot in Persistent mode, 46 minutes, no fast mode. (2026-12-12)

  ![The Airbnb iOS app rebuilt in one shot](https://pbs.twimg.com/amplify_video_thumb/2131793141233487873/img/ZpT9Y-3KlpbMRQWT.jpg)

- [630 reusable styles for C++ videos](https://x.com/petergostev/status/2131482853779349679) by [@petergostev](https://x.com/petergostev) — A 43-second tour of a site and repository with 630 reusable styles for making C++ videos with the model; you can point an agent at the repo. (2026-12-11) [Demo](https://github.com/petergpt/cpp-3d-styles)

  ![630 reusable styles for C++ videos](https://pbs.twimg.com/amplify_video_thumb/2131482538837188608/img/2H28R9URomBsgi-8.jpg)

- [A 15-second motion design video with no outside assets](https://x.com/notjazii/status/2131490904997515461) by [@notjazii](https://x.com/notjazii) — A motion design video the author says took about 15 minutes on xhigh, cost $4.36 in API and used no external assets or image generation. (2026-12-11) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131489280434585601/img/-drQeAE_QWcFWnqt.jpg)

- [A hovercraft explainer site with demo videos](https://x.com/amirhossein693/status/2131840301811548196) by [@amirhossein693](https://x.com/amirhossein693) — A 64-second look at a site about hovercraft and how they work, from a five-line prompt, plus vertical and horizontal demo videos. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131839753582518273/img/MIcCTcTfpVdqLVsU.jpg)

- [A luxury real estate hero concept](https://x.com/HamidoAI1/status/2132042244148384153) by [@HamidoAI1](https://x.com/HamidoAI1) — A 20-second hero concept for luxury real estate that the author says was made without a film crew, render farm or front-end sprint. (2026-12-13) [Preview](https://pbs.twimg.com/amplify_video_thumb/2132042091123322880/img/4T4S1FwNkUtdxFpx.jpg)

- [A site for exploring an IMAX theatre](https://x.com/IMAX_cinema/status/2131909783947280497) by [@IMAX_cinema](https://x.com/IMAX_cinema) — A 17-second look at a site for exploring the inside of an IMAX theatre. Demo linked. (2026-12-13) [Demo](https://imax-seat-view-jp.spicyadage9.chatgpt.site/) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131908736780529664/img/9LhmhscGimGpWGgr.jpg)

- [A visual design test with the Motion harness](https://x.com/_adishj/status/2131587424883212452) by [@_adishj](https://x.com/_adishj) — A 14-second design from one prompt in the motion_so harness; the author says Astra beat Opus 5.5 on visual design. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131587368947982336/img/FYV77pHFLVJJGJK-.jpg)

[All 84](works/websites-ui.md)

<a id="games"></a>

### Games

Games and other playable pieces. Showing 8 of 343.

- [A destruction game from one prompt](https://x.com/mattshumer_/status/2131474253505573013) by [@mattshumer_](https://x.com/mattshumer_) — A browser game where you wreck buildings and watch them come apart. The author says GPT-6.3 Astra made it in one go, and it is playable. (2026-12-11) [Demo](https://www.spawn.co/@mattshumer/aftershock)

  ![A destruction game from one prompt](https://pbs.twimg.com/amplify_video_thumb/2131474037519921152/img/wh2qEhDb9W9OmStM.jpg)

- [Sunwind, a 3D world in one HTML file](https://x.com/TokenGremlin/status/2131553197080576035) by [@TokenGremlin](https://x.com/TokenGremlin) — Sunwind is a 3D game world shown in a 51-second video; the author says it took 1 hour 11 minutes. (2026-12-12)

  ![Sunwind, a 3D world in one HTML file](https://pbs.twimg.com/amplify_video_thumb/2131553070819446785/img/o0dI1g4WJSqz8Q2_.jpg)

- [Slopwater, an underwater game you can play in the browser](https://x.com/theo/status/2131472985521607127) by [@theo](https://x.com/theo) — A 3D game about exploring under the sea, made as a step up from the author's earlier “Fishslop” model test. It is live in the browser. (2026-12-11) [Demo](https://games.tslop.org/slopwater)

  ![Slopwater, an underwater game you can play in the browser](https://pbs.twimg.com/amplify_video_thumb/2131472570616872960/img/RR8bFsgGu0tM-SBu.jpg)

- [A Three.js browser game with 80 Blender meshes](https://x.com/TokenGremlin/status/2131546330287784256) by [@TokenGremlin](https://x.com/TokenGremlin) — A Three.js browser game whose 80 meshes came from Python scripts run in Blender; the author says it took 50 minutes and 2% of the Pro quota. Demo linked. (2026-12-12) [Demo](https://blackrain-last-district-7gz.tokengremlin.chatgpt.site/) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131546136460537856/img/5adVTRQ3ozlDhAUa.jpg)

- [An open-world racing game turned cyberpunk city](https://x.com/TokenGremlin/status/2132062028676112460) by [@TokenGremlin](https://x.com/TokenGremlin) — A racing game built with Python-generated Blender projects, Three.js and WebGPU; the author says two prompts, 1 hour 2 minutes and 3.6% of the Pro quota. (2026-12-13) [Preview](https://pbs.twimg.com/amplify_video_thumb/2132060914308296704/img/q8YVMCaWcyeIChzf.jpg)

- [A racing game from one prompt, built over 24 hours](https://x.com/skirano/status/2131468244158726622) by [@skirano](https://x.com/skirano) — A 3D racing game called LINEA GT: a garage, circuits from snow to canyon to a night city, rain, a cockpit camera and pit stops. (2026-12-11) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131466621113769984/img/q5mB70q-CNTTHPx4.jpg)

- [A realistic futuristic game in the style of GTA](https://x.com/FrenchRapUS/status/2131824202516947186) by [@FrenchRapUS](https://x.com/FrenchRapUS) — A realistic video game set in a futuristic city in the spirit of GTA, shown in a 78-second video; the post says it was made in 12 hours with GPT-6.3 Astra. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131823855551262720/img/agbC0Cy-gTEFVY40.jpg)

- [A dark fantasy RPG in Three.js](https://x.com/TokenGremlin/status/2131539183445446770) by [@TokenGremlin](https://x.com/TokenGremlin) — A dark fantasy RPG with a gothic cathedral, flooded courtyards, huge statues and an armored knight in a cape; built in Three.js, some assets in Blender. (2026-12-11) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131538704523042816/img/Yz7mzJEdNgimceCj.jpg)

[All 343](works/games.md)

<a id="3d-webgl"></a>

### 3D & WebGL

3D scenes, WebGL, and spatial work. Showing 8 of 557.

- [A 12-hour Unreal, fal and Blender preview](https://x.com/xikhar/status/2131710174582960467) by [@xikhar](https://x.com/xikhar) — An 84-second video built with Unreal Engine, fal and Blender; the author says it took 12 hours of work, and the post doesn't say what it shows. (2026-12-12)

  ![A 12-hour Unreal, fal and Blender preview](https://pbs.twimg.com/amplify_video_thumb/2131709398519336960/img/51x6o_nHbwnjgIw5.jpg)

- [6.3 Astra recreates the Sutro Baths in Blender](https://x.com/sharifshameem/status/2131470229683548483) by [@sharifshameem](https://x.com/sharifshameem) — San Francisco's Sutro Baths, destroyed by fire in 1966, rebuilt as a Blender scene and shown in a 60-second 4K flythrough. (2026-12-11)

  ![6.3 Astra recreates the Sutro Baths in Blender](https://pbs.twimg.com/amplify_video_thumb/2131468268355637248/img/okEkGGGRp1eaJiaX.jpg)

- [Afterlight, a global illumination demo in the browser](https://x.com/Dimillian/status/2131676819099361417) by [@Dimillian](https://x.com/Dimillian) — A real-time global illumination demo you can open in a web browser; the author says it started as a clean-room global illumination build. (2026-12-12)

  ![Afterlight, a global illumination demo in the browser](https://pbs.twimg.com/amplify_video_thumb/2131676259318939648/img/QWalpnq3MUB8JRuK.jpg)

- [A Tokyo station platform in Three.js](https://x.com/norio/status/2131707015533871262) by [@norio](https://x.com/norio) — A Three.js scene of a Tokyo station platform; the author says Astra on max made it from the first instruction in under 40 minutes, video included. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131705034618687488/img/QBH0ZxNgX7XSuPoT.jpg)

- [Garden House, a floor plan that opens into a 3D house](https://x.com/adrianabelarde/status/2131606865507414464) by [@adrianabelarde](https://x.com/adrianabelarde) — A 42-second demo in which the flat floor plan of the Garden House unfolds into a three-dimensional house; the author says it was made in one shot. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131606757634183168/img/Blx9eGFVXOJ57AAg.jpg)

- [Sagrada Família's 144-year construction as a timelapse](https://x.com/krishnerkar/status/2131877531280347304) by [@krishnerkar](https://x.com/krishnerkar) — A 2-minute Blender timelapse of the Sagrada Família going up over 144 years; the author says one prompt led to a 20-hour run gathering archives and blueprints. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131872402816765952/img/Xe0SxlHfebtWsjdg.jpg)

- [A scene built with Unreal, Blender and fal in 18 hours](https://x.com/kevin_t_ngo/status/2132139799821820360) by [@kevin_t_ngo](https://x.com/kevin_t_ngo) — A 130-second piece made with Unreal Engine, Blender and fal; the author says it took 18 hours. (2026-12-13) [Preview](https://pbs.twimg.com/amplify_video_thumb/2132138580537692160/img/BKkrNxCEnRiDYblZ.jpg)

- [The world of *Along the River During the Qingming Festival*](https://x.com/Khazix0918/status/2131535183144996911) by [@Khazix0918](https://x.com/Khazix0918) — The scroll painting Along the River During the Qingming Festival turned into a world of its own, shown in a 60-second video; the author says Astra took 3 hours. (2026-12-11) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131534807645696000/img/OBXStcrNXHPA3BnB.jpg)

[All 557](works/3d-webgl.md)

<a id="animation-video"></a>

### Animation & Video

Animation, video, and pieces with sound. Showing 8 of 908.

- [A dog that disappears when you pause](https://x.com/Elizaveta_ai/status/2131841074440118479) by [@Elizaveta_ai](https://x.com/Elizaveta_ai) — A 14-second take on a viral optical illusion: a dog that seems to vanish the moment you pause the video. The author credits GPT-6.3 Astra. (2026-12-12)

  ![A dog that disappears when you pause](https://pbs.twimg.com/amplify_video_thumb/2131841008300101632/img/EgRuwue5uhBOBeKM.jpg)

- [A goal, broken down with arrows and a voiceover](https://x.com/TheMoustafa_/status/2131471102853722370) by [@TheMoustafa_](https://x.com/TheMoustafa_) — The author gave the model a clip of a goal and asked where the defence went wrong. It graded each player and returned a 90-second explainer with arrows, player highlights, a voiceover and a piano score. (2026-12-11)

  ![A goal, broken down with arrows and a voiceover](https://pbs.twimg.com/amplify_video_thumb/2131468514510901248/img/SsBqMYfjz5F1Xj1O.jpg)

- [A live recording turned into a note-by-note guitar lesson](https://x.com/gakonst/status/2131513729556815971) by [@gakonst](https://x.com/gakonst) — The author asked for a lesson on Jimi Hendrix's “Little Wing” from a 1969 live show, with annotations on the video synced to a fretboard and tab. The result is a 4.6-minute lesson. (2026-12-11)

  ![A live recording turned into a note-by-note guitar lesson](https://pbs.twimg.com/amplify_video_thumb/2131513622597890048/img/wU_D1kxWik3LcG82.jpg)

- [“Make the most AI-slop video you possibly can”](https://x.com/MatthewBerman/status/2131483662709592168) by [@MatthewBerman](https://x.com/MatthewBerman) — A 60-second vertical video from a one-line prompt, posted without changes. How it was rendered is not stated. (2026-12-11) [Prompt](works/animation-video.md#most-ai-slop-video-6-3) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131483325835694080/img/1x9RnV1okX7XhD6d.jpg)

- [Daft Punk's One More Time, rebuilt from samples](https://x.com/_mnat_/status/2131543256177750305) by [@_mnat_](https://x.com/_mnat_) — A 78-second video recreating One More Time from samples the model found online, which the author takes as proof of its audio and visual understanding. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131542619528556545/img/f26ZYLPuQabJVfuz.jpg)

- [6.3 Astra rebuilds the Crystal Palace in Blender](https://x.com/Dimillian/status/2131468152685121921) by [@Dimillian](https://x.com/Dimillian) — London's Crystal Palace, destroyed by fire in 1936, rebuilt by the model as a Blender scene and shown in a 60-second 4K film. (2026-12-11) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131286426536792064/img/DxmP4aAt6yYkazbw.jpg)

- [A remake of a well-known Dialyn animation](https://x.com/soranoumihime/status/2132034422165942634) by [@soranoumihime](https://x.com/soranoumihime) — A 9-second remake of a famous animation by Dialyn, which the author says the model rebuilt from scratch. (2026-12-13) [Preview](https://pbs.twimg.com/amplify_video_thumb/2132033642696478720/img/uT21t4AoHeV04-hM.jpg)

- [The "Beat It" guitar solo, simulated in the browser](https://x.com/_mnat_/status/2131961432640258138) by [@_mnat_](https://x.com/_mnat_) — A real-time browser simulation of Eddie Van Halen's Beat It solo, played as his fingers played it; the author says Astra derived the tone from the studio take. (2026-12-13) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131960696363765760/img/L7ASGfRAW9g9BrVU.jpg)

[All 908](works/animation-video.md)

<a id="dataviz"></a>

### Data viz

Data visualization. Showing 8 of 10.

- [A digital wardrobe visualized from receipts and Instagram](https://x.com/ashebytes/status/2131582293676335490) by [@ashebytes](https://x.com/ashebytes) — A 40-second visualization of the author's wardrobe from Gmail receipts and Instagram, which the author says came from one shot. (2026-12-12)

  ![A digital wardrobe visualized from receipts and Instagram](https://pbs.twimg.com/amplify_video_thumb/2131581846810959872/img/4TuRzsmqs9GtaxLK.jpg)

- [A match tracking system with a tactical map](https://x.com/danicrack18_/status/2131887221187752228) by [@danicrack18_](https://x.com/danicrack18_) — A 15-second look at a system being built to track every play: players, a synced tactical map, ball trajectory and a frame-by-frame analysis view. (2026-12-12)

  ![A match tracking system with a tactical map](https://pbs.twimg.com/amplify_video_thumb/2131883571929300992/img/hLiZNwp32tvT2GlR.jpg)

- [A three-month BTC outlook from one chart](https://x.com/AntCaveClub/status/2131594432877367301) by [@AntCaveClub](https://x.com/AntCaveClub) — Given only one BTC chart and no extra data, the model projected the price over the next three months; the clip is 75 seconds. (2026-12-12)

  ![A three-month BTC outlook from one chart](https://pbs.twimg.com/amplify_video_thumb/2131590459629940736/img/uNXf6DvdNsH2-x2L.jpg)

- [A persistent-mode animation](https://x.com/SadAlbert10/status/2131489734124040660) by [@SadAlbert10](https://x.com/SadAlbert10) — A 14-second animation the author calls a persistent-mode animation; the post doesn't say more about what it shows. (2026-12-11) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131489572886585345/img/ZADHZpIsX6ibplZM.jpg)

- [A timeline of AI progress across labs](https://x.com/bil0090/status/2131852766486126659) by [@bil0090](https://x.com/bil0090) — A nearly three-minute timeline comparing how AI looked at the start of the year with now, across labs and models. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131852475908943872/img/Y27lVl56FUEC_6Kd.jpg)

- [An issue tracker visualization built on Astra Max](https://x.com/_nodelay/status/2131758916178743682) by [@_nodelay](https://x.com/_nodelay) — A 59-second visualization of an issue tracker, which the author says was built with Astra on the Max setting. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131758776730685440/img/5k0s4HmJSzNC_wAy.jpg)

- [A sheet music visualization](https://x.com/rvm0n_/status/2131885467742453979) by [@rvm0n_](https://x.com/rvm0n_) — A 65-second sheet music visualization made with GPT-6.3 Astra; the post gives no other detail. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131883250029064194/img/Tu639NPt6HRmg_8a.jpg)

- [A more interesting scatterplot](https://x.com/zswang24/status/2131504274060480616) by [@zswang24](https://x.com/zswang24) — A 22-second clip in which the author asks Astra to make their scatterplot a little more interesting. (2026-12-11) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131502862706581504/img/zDCuZsA6sUzkNEoz.jpg)

[All 10](works/dataviz.md)

<a id="agents-automation"></a>

### Agents & Automation

Agents and automation. Showing 8 of 98.

- [Detecting motion from wifi signals with ESP32 boards](https://x.com/josegarciaor/status/2132056423597322548) by [@josegarciaor](https://x.com/josegarciaor) — A 16-second test of whether several home ESP32 boards could detect movement from wifi waves, with no camera or other sensors. (2026-12-13) [Preview](https://pbs.twimg.com/amplify_video_thumb/2132055493120004096/img/2ej_jX1iWhsed1Xj.jpg)

- [A playbook for automating long-form YouTube videos](https://x.com/DamianoNotes/status/2131809442039505022) by [@DamianoNotes](https://x.com/DamianoNotes) — A 72-second video the author says was ideated and made entirely by the model with no references, plus a playbook of skills and prompts. Demo linked. (2026-12-12) [Demo](https://damkit.pages.dev/) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131809288569921536/img/GC22Maw0UdAxvtKm.jpg)

- [A physical engineering claim with a short clip](https://x.com/adamdotnew/status/2131552297465581998) by [@adamdotnew](https://x.com/adamdotnew) — A 17-second clip with the author's claim that GPT-6.3 Astra leads at physical engineering; the post doesn't say what the clip shows. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131550707866275840/img/5ad7CAcINVBVuBZL.jpg)

- [Working out how far to lower the blinds](https://x.com/_hansonw/status/2131932917278654816) by [@_hansonw](https://x.com/_hansonw) — A 17-second demo in which the model is given an address, a LiDAR scan of a room and seven photos to work out how far to lower the blinds. (2026-12-13) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131931866307670016/img/4KLEHLOe62EyEHCc.jpg)

- [The model editing in DaVinci Resolve via MCP](https://x.com/ForwardEditor/status/2131506886113427584) by [@ForwardEditor](https://x.com/ForwardEditor) — A 44-second demo of the model working inside DaVinci Resolve through MCP. (2026-12-11) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131506281412210688/img/rWdPLI4Fqe1zgG7K.jpg)

- [A Persistent-mode result from a three-line prompt](https://x.com/he__ta/status/2131735951580033167) by [@he__ta](https://x.com/he__ta) — A 57-second result; the author says Persistent mode, one shot, and a prompt of only three lines. The post doesn't say what it is. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131735570334502912/img/uubpmdh6M4sPiJ1M.jpg)

- [DaVinci Resolve driven through MCP](https://x.com/eback_4u/status/2131640071124365748) by [@eback_4u](https://x.com/eback_4u) — A 30-second demo in which the model operates DaVinci Resolve itself through MCP. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131639715715760128/img/y1-3wQG1PrKBi_sT.jpg)

- [A 3D map channel recreated from one prompt](https://x.com/finnardley/status/2131856696058560600) by [@finnardley](https://x.com/finnardley) — A 61-second recreation of a large 3D map video channel; the author says one prompt and $0 on video generation, with a free workflow and skill. Demo linked. (2026-12-12) [Demo](https://finnardley.com/kitss) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131854536306200576/img/QwG1UBhb6dlrgblx.jpg)

[All 98](works/agents-automation.md)

<a id="creative-coding"></a>

### Creative coding

Creative coding, plus code works that did not fit a narrower shelf. Showing 8 of 451.

- [An attempt to use the model as a lie detector](https://x.com/aimikoda/status/2131560823101546625) by [@aimikoda](https://x.com/aimikoda) — An 82-second video of the author trying the model as a lie detector; the post gives no details of the method or the result. (2026-12-12)

  ![An attempt to use the model as a lie detector](https://pbs.twimg.com/amplify_video_thumb/2131560308162383873/img/2lxWtyg69QfuW1SP.jpg)

- [Theo's 23-minute video on GPT-6.3 Astra](https://x.com/theo/status/2131469258349818179) by [@theo](https://x.com/theo) — A roughly 23-minute video from Theo, whose post calls it the best model ever made; it is commentary on the model rather than a single work. (2026-12-11)

  ![Theo's 23-minute video on GPT-6.3 Astra](https://pbs.twimg.com/amplify_video_thumb/2131468711362252800/img/AhKN3kf-1N7TLcn4.jpg)

- [A 64 KiB demo in ARM assembly](https://x.com/0x00B1/status/2131492760255369600) by [@0x00B1](https://x.com/0x00B1) — A demoscene-style audiovisual piece that fits in 64 KiB, written entirely in ARM assembly to run on an M5. The author says the model wrote it in one go. (2026-12-11)

  ![A 64 KiB demo in ARM assembly](https://pbs.twimg.com/amplify_video_thumb/2131492364266934272/img/-S3Tl_9X2rtIkWKh.jpg)

- [Sci-fi worlds, ships and a dungeon game, every asset made from scratch](https://x.com/davis7/status/2131482130106773628) by [@davis7](https://x.com/davis7) — A 7-post thread. It opens with a 172-second 4K sci-fi concept film, then shows a stealth ship flying through a hangar, a first-person dungeon with three-player support, and more. (2026-12-11) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131474850430803968/img/xU4ScYseW2Dnz86M.jpg)

- [A short piece marking the GPT-6.3 release](https://x.com/ydmdv/status/2131747260471922905) by [@ydmdv](https://x.com/ydmdv) — A 27-second video the author made in Codex one morning to mark GPT-6.3's launch; the post doesn't say what it shows. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131746980464357377/img/4woa5MNpbyK6iH0f.jpg)

- [A 36-second clip the author found baffling](https://x.com/soyukke_game/status/2131515043137368373) by [@soyukke_game](https://x.com/soyukke_game) — A 36-second video; the Japanese post is only a laughing reaction and doesn't say what it shows. (2026-12-11) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131514962858409984/img/-7AGsIu88ShVlo-b.jpg)

- [Craig Federighi rendered in C++](https://x.com/petergostev/status/2131487507871322476) by [@petergostev](https://x.com/petergostev) — An 18-second clip of Craig Federighi made 100% in C++ code; the author's second attempt at the same subject. (2026-12-11) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131487348881809411/img/M7SSjOCf_Bk0um6c.jpg)

- [Goku in Super Saiyan 3, drawn step by step](https://x.com/teKa088/status/2131741919051137442) by [@teKa088](https://x.com/teKa088) — A 1-minute video showing the whole process of drawing Goku in his Super Saiyan 3 form; the author says a simple prompt produced it in 5 minutes. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131740989156929536/img/0JKbU8DydBYkcuZy.jpg)

[All 451](works/creative-coding.md)

<a id="use-cases"></a>

## Use Cases

A real task explained or simulated with the model. Showing 8 of 44.

- [A test on a hard set of radiology images](https://x.com/elietoubiana/status/2131530157823594789) by [@elietoubiana](https://x.com/elietoubiana) — A 12-second clip of the model being tested on the author's hardest radiology images; the post doesn't give results. (2026-12-11) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131530101099773952/img/pF2p7S7xNnwMOQXV.jpg)

- [An immune cell signaling simulator](https://x.com/DeryaTR_/status/2131507984966504682) by [@DeryaTR_](https://x.com/DeryaTR_) — A 2-minute demo of an immune cell signaling simulator; the author believes it is the most complex one ever built. (2026-12-11) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131507766837530624/img/yU1vZXQi-b-nWIjz.jpg)

- [Inside a TSMC fab, in Blender](https://x.com/0interestrates/status/2131570192144908325) by [@0interestrates](https://x.com/0interestrates) — A 2.5-minute Blender tour inside a TSMC fab, which the author asked for to learn how chips are made. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131564212166262784/img/x_guOdoSBnRw7fS8.jpg)

- [Testing visual understanding, then explaining the process](https://x.com/rileybrown/status/2132117315500249128) by [@rileybrown](https://x.com/rileybrown) — A 6-minute video in which the author tests the model's visual understanding and then has it explain how it did everything. (2026-12-13) [Preview](https://pbs.twimg.com/amplify_video_thumb/2132117232553537536/img/pAZjGrHNrfLd2N84.jpg)

- [Dance choreography blocked out with practice visuals](https://x.com/khajochi/status/2131963981061669166) by [@khajochi](https://x.com/khajochi) — A 44-second video in which the model breaks a dance routine into positions and makes visuals to practise along with, per the Thai post. (2026-12-13) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131962438090407936/img/FrK-ebAQEG9eENv4.jpg)

- [Comparing a score in a video with the actual playing](https://x.com/zubububu/status/2132004146098385295) by [@zubububu](https://x.com/zubububu) — An 18-second page the model produced from the request to compare a video's score with the player's actual moves and show the differences. (2026-12-13) [Prompt](works/use-cases.md#zubububu-385295) [Preview](https://pbs.twimg.com/amplify_video_thumb/2132004019027759104/img/98V7iOpmcrLscWK-.jpg)

- [A breakdown of the last two laps at Abu Dhabi 2021](https://x.com/vincenzolandino/status/2131914711684018509) by [@vincenzolandino](https://x.com/vincenzolandino) — A 139-second video in which the model breaks down the final two laps of the 2021 Abu Dhabi race; the post says little more. (2026-12-13) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131914625197256704/img/1tl2m62s1RPTJFbr.jpg)

- [An HTML explainer of how a cordless drill works](https://x.com/ali_nojoumi/status/2131749091768189081) by [@ali_nojoumi](https://x.com/ali_nojoumi) — A 64-second look at a single HTML file the model made when asked for a general explanation of how a cordless drill works. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131745669085827072/img/jd-6__m40G1hwz7K.jpg)

[All 44](works/use-cases.md)

<a id="prompts"></a>

## Prompts

Entries that include a public prompt. They also stay in their topic category. Showing 8 of 225.

- [“Make the most AI-slop video you possibly can”](https://x.com/MatthewBerman/status/2131483662709592168) by [@MatthewBerman](https://x.com/MatthewBerman) — A 60-second vertical video from a one-line prompt, posted without changes. How it was rendered is not stated. (2026-12-11) [Prompt](works/prompts.md#most-ai-slop-video-6-3) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131483325835694080/img/1x9RnV1okX7XhD6d.jpg)

- [Guitar tab written from a performance video](https://x.com/TacKn79/status/2131744659064172714) by [@TacKn79](https://x.com/TacKn79) — The author sent the model a video from another post with just a request to write tablature; this 84-second clip shows the TAB it produced, on ChatGPT Plus. (2026-12-12) [Prompt](works/prompts.md#tackn79-172714) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131744611022630912/img/pZKK7-60CxAEfjEW.jpg)

- [A pirate-ship cannon battle game in Three.js](https://x.com/akakuma0219/status/2131561938668945746) by [@akakuma0219](https://x.com/akakuma0219) — A Three.js game in which pirate ships trade cannon fire, built from a one-line request; the author says it took 20 minutes, code only, no Blender. (2026-12-12) [Prompt](works/prompts.md#akakuma0219-945746) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131561086994497536/img/zKp-h-R_0_nFpOG4.jpg)

- [A full music video for Jay Chou's Dao Xiang](https://x.com/LanzhiAI/status/2131782281404506400) by [@LanzhiAI](https://x.com/LanzhiAI) — A 3:43, 1080p music video for Jay Chou's Dao Xiang from one line; the author says it took 13.5 minutes, fetched the song itself and cut 61 shots to the beat. (2026-12-12) [Prompt](works/prompts.md#lanzhiai-506400) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131781736946077696/img/JxpjMruHuZ2RuxIO.jpg)

- [A Three.js scene with global illumination in 33 minutes](https://x.com/norio/status/2132064425373016086) by [@norio](https://x.com/norio) — A Three.js scene with HDR global illumination; the author says Max effort, 33 minutes, and added the plane and crows afterward. Prompt shared. (2026-12-13) [Prompt](works/prompts.md#norio-016086) [Preview](https://pbs.twimg.com/amplify_video_thumb/2132063135528067072/img/3A7yzac1Gmggk3lf.jpg)

- [Cloud Lab, a WebGL cloud you can slice and fly through](https://x.com/OdinLovis/status/2131825651758125216) by [@OdinLovis](https://x.com/OdinLovis) — A WebGL library based on research into cloud light scattering: cut a cloud open, shift the sun, and fly through the opening in real time. Code and demo linked. (2026-12-12) [Prompt](works/prompts.md#odinlovis-125216) [Demo](https://github.com/lovisdotio/cloud-lab) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131825545273057280/img/Ms3snE8pKnM5cmEe.jpg)

- [A Higgsfield launch video in 26 minutes](https://x.com/baran__robin/status/2131546810984603878) by [@baran__robin](https://x.com/baran__robin) — A 30-second launch video for Higgsfield from a one-line prompt; the author says it took 26 minutes. (2026-12-12) [Prompt](works/prompts.md#baran-robin-603878) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131544282443988992/img/xtZHfYhs--CMTDQw.jpg)

- [A Ferrari 458 Italia V8 engine build video](https://x.com/Melothemyth777/status/2131670599596650608) by [@Melothemyth777](https://x.com/Melothemyth777) — A 90-second video starting with building the 458 Italia's V8; the author says one prompt and 2 hours 11 minutes on the ultra setting. (2026-12-12) [Prompt](works/prompts.md#melothemyth777-650608) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131670207110217728/img/D7K3rvPZM5h0lOq2.jpg)

[All 225](works/prompts.md)

<a id="tutorials"></a>

## Tutorials & Guides

Tutorials, migration notes, and how-to writeups. Showing 7 of 7.

- [C++ 3D styles: 630 looks for code videos](https://github.com/petergpt/cpp-3d-styles) by @Peter Gostev — 630 animation styles, each with a six-second film, a look recipe and the C++ that rendered it, plus a Code to Video agent skill.

- [gpt-review: a second-opinion code review skill](https://github.com/davidondrej/skills) by @David Ondrej — A set of agent skills; gpt-review launches an independent GPT‑6.3 Astra code review and returns it as is.

- [Directing GPT‑6.3 Astra to make its own launch video](https://x.com/dkundel/status/2131522632688291959) by @Dominik Kundel — An article by an OpenAI developer-experience engineer: the concept brief, a HyperFrames motion library, and the rounds of feedback in one Codex thread.

- [Migrate to the Responses API](https://developers.openai.com/api/docs/guides/migrate-to-responses) by [@OpenAI](https://openai.com) — How Chat Completions maps onto Responses. The examples use gpt-6.3-astra.

- [OpenAI’s 6.3 guide in short, with a prompt to audit your setup](https://x.com/Voxyz_ai/status/2131467351472365956) by @Vox — The migration guide boiled down (persistent mode, audio and video, the removed Pro and Ultrafast modes) and a prompt that checks your setup against it.

- [Using 6.3’s hearing for music practice](https://x.com/sound4movement/status/2131466762399162531) by @Michael Wall — An article by a musician from the early test group: practice feedback, ear-training tools he built, and Blender animations of hands and piano action made from performance video.

- [The two prompts behind the Sutro Baths Blender scene](https://x.com/sharifshameem/status/2131472455046930477) by @Sharif Shameem — The author explains the method: one prompt to recreate the building, a second telling the model to keep improving it until it looked photorealistic. His X bio says he works at OpenAI.

[All 7](works/tutorials.md)

<a id="benchmarks"></a>

## Benchmarks & Evaluations

Evaluations and benchmarks. Scores belong to the publisher, not to this list. Showing 11 of 11.

- [Arena: first in Code Arena WebDev](https://x.com/arena/status/2131473765905363080) by @Arena — From people voting between two models’ builds, GPT‑6.3 Astra (Max) ranked first on the WebDev board with 1829 points.

- [Artificial Analysis: Intelligence Index results](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) by [@Artificial Analysis](https://artificialanalysis.ai) — Independent runs: 64 at max effort, one point behind Claude Fable 5.2, about $6.13 per task, per-eval scores, and a higher hallucination rate than 6.2.

- [Bug Hunt Bench](https://github.com/phuryn/bug-hunt-bench) by @phuryn — 105 real bugs in two production repositories; GPT‑6.3 Astra at max effort leads with 64.7, with the time and cost of each run.

- [Blood on the Clocktower eval](https://github.com/dwarkeshsp/clocktower) by @Dwarkesh Patel — A social-deduction game eval; GPT‑6.3 Astra tops the table after 226 games played on release day.

- [CodeRabbit: 6.3 as a code reviewer](https://www.coderabbit.ai/blog/gpt-6-3-astra-code-review) by @CodeRabbit — A review test on 69 known open-source bugs: it caught 65.2% and 72.5% in two runs, and comment precision rose from 12.2% (6.2) to 31.5%.

- [NYT Connections benchmark](https://github.com/lechmazur/nyt-connections) by @Lech Mazur — 940 NYT Connections puzzles with extra trick words; GPT‑6.3 Astra (high) scores 98.58%.

- [Creative-writing benchmark](https://github.com/lechmazur/writing) by @Lech Mazur — Stories must use ten required elements; GPT‑6.3 Astra (high) ranks first.

- [NAGI Bench: one prompt, many models](https://github.com/nagi-studio/nagi-bench) by @NAGI STUDIO — The same prompt across models and harnesses, with runnable outputs side by side, including 35 GPT‑6.3 Astra runs in Codex CLI.

- [Pelecanus: the same 3D scene across models](https://github.com/niaonao/pelecanus) by @niaonao — A gallery of three.js “pelican riding a bicycle” scenes from many models, with GPT‑6.3 Astra Ultra and Max builds added on Dec 12.

- [Vals AI: results on about 27 benchmarks](https://www.vals.ai/models/openai_gpt-6.3-astra) by [@Vals AI](https://www.vals.ai) — Vals AI’s own runs: first of 31 models on the Vals Index (71.74%), with weaker ranks on some tasks, such as tax work.

- [Code Migration leaderboard](https://www.vals.ai/benchmarks/code-migration-v1-1) by [@ValsAI](https://www.vals.ai) — Code-migration benchmark cited in OpenAI's GPT-6.3 Astra launch post.

[All 11](works/benchmarks.md)

<a id="comparisons"></a>

## Comparisons

The same task across more than one model. Showing 8 of 394.

- [Video editing: GPT-6.3 Astra, GPT-6.2 and Opus 5.5](https://x.com/motion_so/status/2131491238235025830) by [@motion_so](https://x.com/motion_so) — A 78-second comparison of three models on video editing, all run in the Motion harness. (2026-12-11)

  ![Video editing: GPT-6.3 Astra, GPT-6.2 and Opus 5.5](https://pbs.twimg.com/amplify_video_thumb/2131491206672842752/img/YMDZxofVKY9ipvUr.jpg)

- [Astra against other near-top models, designed in Backplane](https://x.com/BackplaneWorks/status/2131511128861888772) by [@BackplaneWorks](https://x.com/BackplaneWorks) — A 69-second comparison of Astra with other leading models including Claude Fable, with the comparison designed in Backplane. (2026-12-11)

  ![Astra against other near-top models, designed in Backplane](https://pbs.twimg.com/amplify_video_thumb/2131510699100651520/img/MOJ4hHOEI0zF8xRE.jpg)

- [Astra vs Opus 5.5 on a reference video](https://x.com/liu8in/status/2131468278065397812) by [@liu8in](https://x.com/liu8in) — A 31-second side-by-side of both models recreating a reference video from another account; the author says Astra won by a wide margin. (2026-12-11)

  ![Astra vs Opus 5.5 on a reference video](https://pbs.twimg.com/amplify_video_thumb/2131468061320581120/img/1249NFca5t2uLJWj.jpg)

- [A 2-hour coding session, Astra versus Fable 5.2](https://x.com/kunchenguid/status/2131960149325783486) by [@kunchenguid](https://x.com/kunchenguid) — A two-hour continuous session comparing both models head to head, launching a Cloudflare site end to end and building an agent skill. (2026-12-13) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131943939603382272/img/33iIqcEHh6x_nA5T.jpg)

- [Early impressions: GPT-6.3 Astra versus GPT-6.2](https://x.com/emollick/status/2131471744556802165) by [@emollick](https://x.com/emollick) — A 38-second clip alongside the author's early testing, saying Astra is more steerable and far more pleasant to use than GPT-6.2. (2026-12-11) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131471142825144320/img/evMx2tttBChvf_z0.jpg)

- [Toy soldier carved from a log — GPT-6.3 Astra vs Opus 5.6](https://x.com/N1njaCodex/status/2129369655806713966) by [@N1njaCodex](https://x.com/N1njaCodex) — Given the same reference and task, both models carved a toy soldier out of a wooden log; GPT-6.3 Astra took 15 minutes and $5.38, Opus 5.6 took 21 minutes and $7.98. (2026-12-06) [Preview](https://video.twimg.com/amplify_video/2129369366990872576/vid/avc1/1080x1504/T0K66Ux7-svzZ6Bw.mp4)

- [Red supercar on Christmas night: Astra vs Opus 5.6](https://x.com/0chob/status/2130723847787712981) by [@0chob](https://x.com/0chob) — Two models given one Three.js prompt for a 20-second red supercar heading home at Christmas; the author says Astra looks far better. (2026-12-09) [Prompt](works/comparisons.md#0chob-712981) [Preview](https://pbs.twimg.com/amplify_video_thumb/2130687117881647104/img/tavWnTxpIAdtyNSq.jpg)

- [GPT-6.3 Astra and Opus 5.6 compared](https://x.com/HHAJIMINB/status/2129348166936039480) by [@HHAJIMINB](https://x.com/HHAJIMINB) — A 21-second side-by-side; the author says the gap favoured GPT-6.3 Astra, though the post doesn't state the task. (2026-12-05) [Preview](https://pbs.twimg.com/amplify_video_thumb/2129304467287748608/img/l6KtzvZIMWESNkpX.jpg)

[All 394](works/comparisons.md)

<a id="tools"></a>

## Tools & Integrations

Clients, SDKs, and integrations. Showing 10 of 10.

- [A Fable of Codexes: Claude runs a team of 6.3 workers](https://github.com/jvogan/a-fable-of-codexes) by @jvogan — Claude Code skills in which Claude Fable 5.2 plans the work and hands it to parallel Codex workers running GPT‑6.3 Astra, with a review before each merge.

- [antigravity-codex-worker](https://github.com/lbc9168/antigravity-codex-worker) by @lbc9168 — An Antigravity skill that runs the local Codex CLI as a sandboxed worker, using GPT‑6.3 Astra at medium effort by default.

- [ChatGPT](https://chatgpt.com/) by [@OpenAI](https://openai.com) — The launch post says GPT-6.3 Astra is rolling out here for Plus, Pro, Business, Edu, and Enterprise.

- [Codex in ChatGPT](https://chatgpt.com/codex) by [@OpenAI](https://openai.com) — Codex product page in ChatGPT.

- [Math-To-Manim: math animations, with a 6.3 package](https://github.com/HarleyCoops/Math-To-Manim) by @HarleyCoops — A text-to-Manim pipeline for math and physics animations; its GPT‑6.3 Astra package plans the concepts, storyboards them and checks the renders.

- [Codex CLI](https://github.com/openai/codex) by [@OpenAI](https://openai.com) — OpenAI’s open-source coding agent; from release 0.177.3 its default model is GPT‑6.3 Astra.

- [openai-node](https://github.com/openai/openai-node) by [@openai](https://github.com/openai) — Official Node.js SDK used in the API examples.

- [openai-python](https://github.com/openai/openai-python) by [@openai](https://github.com/openai) — Official Python SDK used in the API examples.

- [agent-demos: prompts and full outputs of 6.3 builds](https://github.com/RezAIT00/agent-demos) by @RezAIT00 — Fixed prompts for coding agents and each model’s full output (HTML, video, notes), including GPT‑6.3 Astra’s Rose Window and Lanternfall builds.

- [Codex CLI 0.177.3](https://github.com/openai/codex/releases/tag/rust-v0.177.3) by [@openai](https://github.com/openai) — Release notes: GPT-6.3 Astra becomes the default model in the bundled catalog, and is listed for Amazon Bedrock and Google Vertex AI. (2026-12-11)

[All 10](works/tools.md)

<a id="official"></a>

## Official Resources

Pages published by OpenAI. Showing 14 of 22.

- [ChatGPT release notes (Dec 11, 2026)](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) by [@OpenAI](https://openai.com) — The rollout of GPT‑6.3 Astra in ChatGPT, and analysis of uploaded video and audio.

- [What’s new in ChatGPT and Codex](https://learn.chatgpt.com/docs/whats-new/gpt-63-astra) by [@OpenAI](https://openai.com) — Where to pick the model in ChatGPT and Codex, what audio and video analysis can do, and how to turn on Persistent mode.

- [Long-running work: Persistent mode in Codex](https://learn.chatgpt.com/docs/long-running-work) by [@OpenAI](https://openai.com) — How Persistent mode keeps the model working toward a goal without new prompts, and a warning that it can use many more tokens.

- [API pricing](https://developers.openai.com/api/docs/pricing) by [@OpenAI](https://openai.com) — Processing tiers and billing details. The GPT-6.3 Astra model page points here.

- [Audio understanding (API guide)](https://developers.openai.com/api/docs/guides/audio-understanding) by [@OpenAI](https://openai.com) — Send audio straight to the Responses API so the model can analyze speech, music and background sound without a transcript; up to 20 minutes per recording.

- [Introducing GPT‑6.3 Astra (launch post)](https://openai.com/index/introducing-gpt-6-3-astra) by [@OpenAI](https://openai.com) — OpenAI’s announcement: what improved, native audio and video input, persistent mode, prices, and its own benchmark table.

- [API model page: gpt-6.3-astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra) by [@OpenAI](https://openai.com) — Context window (1,050,000 tokens), maximum output (128,000), prices including the long-context rate, supported endpoints, tools and rate limits.

- [Persistent reasoning (API guide)](https://developers.openai.com/api/docs/guides/persistent-reasoning) by [@OpenAI](https://openai.com) — How to let the model work on one request for up to 24 hours, with sample requests that set a deadline and use the hosted clock tool.

- [GPT‑6.3 Astra system card](https://deploymentsafety.openai.com/gpt-6-3-astra) by [@OpenAI](https://openai.com) — OpenAI’s safety report: Preparedness ratings, and jailbreak, alignment, audio and video safety, prompt injection and hallucination tests.

- [Using GPT‑6.3: migration and prompting guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra) by [@OpenAI](https://openai.com) — OpenAI’s developer guide: the new API features, how to move from 6.2 (Pro and Ultrafast modes are gone), and prompt snippets from the Codex system prompt.

- [Video understanding (API guide)](https://developers.openai.com/api/docs/guides/tools-video-understanding) by [@OpenAI](https://openai.com) — The video_read tool lets the model choose which parts of a video to look at and listen to.

- [The launch film 6.3 Astra made itself](https://x.com/OpenAI/status/2131466959531442389) by [@OpenAI](https://x.com/OpenAI) — OpenAI's launch film for the model. OpenAI says the model made it end to end. We have not found a public account of how it was made, or how much people steered it. (2026-12-11) [Demo](https://openai.com/index/introducing-gpt-6-3-astra) [Preview](https://pbs.twimg.com/media/HZSqUCta8AA8gsE.jpg)

- [OpenAI Devs launch video for GPT-6.3 Astra](https://x.com/OpenAIDevs/status/2131467777986945381) by [@OpenAIDevs](https://x.com/OpenAIDevs) — A 76-second launch video from @OpenAIDevs presenting GPT-6.3 Astra as its top model for coding, design and professional work. (2026-12-11) [Preview](https://pbs.twimg.com/media/HZR-9F9bcAADf1_.jpg)

- [ChatGPT's comparison of GPT-6.3 Astra and GPT-6.2](https://x.com/ChatGPT/status/2131482018211140040) by [@ChatGPT](https://x.com/ChatGPT) — A 49-second video from the ChatGPT account setting GPT-6.3 Astra against GPT-6.2, with a demo link; the post doesn't say what task they were given. (2026-12-11) [Demo](https://openai.com/index/introducing-gpt-6-3-astra) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131481596868100097/img/26dhyxruuT2GZR5m.jpg)

[All 22](works/official.md)

<a id="community"></a>

## Community & News

Notes and reporting from other people. Showing 12 of 12.

- [Every Vibe Check: good, and still not enough](https://every.to/vibe-check/gpt-6-3) by @Katie Parrott (Every) — Every’s day-one review against Claude Opus 5.5 and Fable 5.2 for writing, coding and 3D; the full text is for subscribers, the video is free.

- [Flavio Copes: a hands-on deep dive](https://flaviocopes.com/gpt-6-3-astra) by @Flavio Copes — Tests next to 6.2: a video and audio bug report, four web designs, four coding tasks with hidden tests, API speed and persistent mode, with request code.

- [How I AI: 72 hours with GPT‑6.3 Astra](https://www.lennysnewsletter.com/p/i-hated-gpt-62-gpt-63-astra-changed) by @Claire Vo (How I AI) — An episode and write-up from early access, including a 12-hour Persistent-mode run with 70 subagents that removed close to 250,000 lines of code.

- [Latent Space: the launch-day roundup](https://latent.space/p/ainews-template-substack-style-c0d3c3f9f64c1b07) by @swyx (Latent Space) — A long roundup that keeps OpenAI’s claims, independent evals, hands-on reviews and critical takes apart, with a link for each.

- [Matt Shumer: a review after a week of early access](https://somethingbig.ai/gpt-6-3-review) by @Matt Shumer — A long review with demos; it praises coding and 3D, and lists weak spots: stopping early, narrowing hard problems, and weak writing for other readers.

- [Matthew Berman: notes from early access](https://x.com/MatthewBerman/status/2131467187487752305) by @Matthew Berman — Short notes: a better personality than 6.2, willing to push back, strong at optimization and 3D, and sometimes too eager with unrelated local files.

- [Simon Willison on GPT‑6.3 Astra](https://simonwillison.net/2026/Dec/11/gpt-63-astra) by [@Simon Willison](https://github.com/simonw) — A developer’s quick read: the key API facts, how video_read and persistent reasoning look in a request, and his pelican test at five effort levels.

- [The Verge: native video and audio](https://www.theverge.com/ai-artificial-intelligence/1054987/openai-gpt-6-3-astra) by @Emma Roth (The Verge) — A short news report: audio and video input, persistent mode, the cybersecurity rating, and OpenAI’s note that the model sometimes did more than asked.

- [ChatGPT and Codex changelog](https://learn.chatgpt.com/docs/changelog) by [@OpenAI](https://openai.com) — The 11 December 2026 entry for Codex CLI 0.177.3 says GPT-6.3 Astra is the default model in the bundled catalog. (2026-12-11)

- [A clip of xQc reacting to GPT-6.3 Astra](https://x.com/topgamerely/status/2131538301098090747) by [@topgamerely](https://x.com/topgamerely) — A 54-second clip of streamer xQc saying he loaded the model and put the company card to work; it is a reaction, not a work. (2026-12-11) [Preview](https://pbs.twimg.com/ext_tw_video_thumb/2131538274065809408/pu/img/UAMv1BpdayyMdx6C.jpg)

- [A one-day review of 6.3 Astra with a 2-minute video](https://x.com/THE0129/status/2131930575191814148) by [@THE0129](https://x.com/THE0129) — The author's day-one impressions compared with other subscriptions, plus a clip they say is a two-minute video made on Ultra with very few tokens. (2026-12-13) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131929993831952384/img/xk4EtJ8Z6t0ovIBZ.jpg)

- [An Astra review run in Medium mode](https://x.com/ernest_goe/status/2131600379217358915) by [@ernest_goe](https://x.com/ernest_goe) — A 16-second test; the author says it took 7 minutes 6 seconds on Medium mode and 7% of the 5-hour quota. (2026-12-12) [Preview](https://pbs.twimg.com/amplify_video_thumb/2131600325471883264/img/vN6QHi8swaqOyBWQ.jpg)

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

**Placeholder.** Checked on 15 December 2026: [APIPod's endpoint conventions](https://docs.apipod.ai/endpoint-conventions) document `https://api.apipod.ai` for image and video tasks, with stable paths under `/v1`. An OpenAI-native synchronous images API lives under `/openai/v1` ([images guide](https://docs.apipod.ai/openai-image-sync); long image calls use `https://api-sync.apipod.ai`). Those pages do not document a chat-completions base URL, the model id `codex/gpt-6.3-astra`, or a price for it. Confirm the base URL, model id, and price in your APIPod account before you rely on them. [Authentication](https://docs.apipod.ai/authentication) shows `Authorization: Bearer`.

```bash
# PLACEHOLDER host. Not verified on docs.apipod.ai. Replace it before use.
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
    # PLACEHOLDER. Replace with the base URL confirmed in your APIPod account.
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
  // PLACEHOLDER. Replace with the base URL confirmed in your APIPod account.
  baseURL: "https://APIPOD_OPENAI_BASE_URL_UNVERIFIED/v1",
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
