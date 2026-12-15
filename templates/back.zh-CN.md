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
