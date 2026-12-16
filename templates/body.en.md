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
