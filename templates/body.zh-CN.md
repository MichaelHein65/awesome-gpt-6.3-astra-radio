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
