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
