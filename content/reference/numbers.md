---
title: Numbers sheet
lead: "Models, prices, chips, licences, frameworks: read between 23 and 28 December 2026. Numbers grow old faster than ideas. Look at the date, then at the source."
---
## Rented models

Dollars per million tokens: read, read from the cache, written. Ordinary rate, without discounts. [[documented]]

| Provider | Large | Medium | Small | Source |
|---|---|---|---|---|
| **OpenAI** | GPT-6.3 Astra:<br>8 / 0.40 / 40 | GPT-6.2 Sol:<br>2 / 0.10 / 10 | GPT-6 Luna:<br>0.10 / 0.01 / 0.50 | [Prices](https://developers.openai.com/api/docs/pricing?lang=en) |
| **Anthropic** | Fable 5.2:<br>8 / 0.20 / 40<br>Opus 5.6:<br>4 / 0.20 / 20 | Sonnet 5.6:<br>2 / 0.10 / 10 | Haiku 5.5:<br>0.10 / 0.01 / 0.50 | [Prices](https://platform.claude.com/docs/en/about-claude/pricing?hsLang=en) |
| **Google** (copy of 26 October) | Gemini 4 Argon:<br>4 / 0.20 / 20 | 3.8 Flash:<br>0.75 / 0.075 / 3.75, **double from 1 January 2027** | 3.1 Flash-Lite:<br>0.25 / 0.025 / 1.50 | [Prices](https://ai.google.dev/pricing?authuser=55) |
| **xAI** | Grok 4.7:<br>2 / 0.50 / 6 | Grok 4.3:<br>1.25 / 0.20 / 2.50 | | [Prices](https://docs.grok.com/developers/pricing.md) |
| **DeepSeek** (off-peak) | V4 Pro:<br>0.66 / 0.022 / 1.98 | | V4.1 Flash:<br>0.15 / 0.003 / 0.60 | [Prices](https://api-docs.deepseek.com/quick_start/pricing) |
| **Mistral** | Large 4:<br>0.70 / 0.07 / 2.10 | | 5 Nano:<br>0.105 / 0.0125 / 0.30 | [Prices](https://docs.mistral.ai/inference/pricing) |

What the table hides:

- **Long inputs** cost more at some: OpenAI above 272,000 tokens (reading double), Haiku 5.5 above 100,000 (five times), Grok 4.7 from 200,000 (double).
- **Tokens differ in size.** The same text gives a different number of tokens with each provider. Measure with your own texts.
- **Batches** (answer within hours) cost half at OpenAI, Anthropic and Google.
- **DeepSeek** costs double at peak times: in India 6:30 to 9:30 and 11:30 to 15:30, Monday to Friday.

## Open models

Total and active size in billions of parameters. [[documented]]

| Model | Total / active | Context | Licence |
|---|---|---|---|
| [gpt-oss-20b](https://raw.githubusercontent.com/openai/gpt-oss/main/README.md) | 21 / 3.6 | 131,072 | Apache 2.0 |
| [gpt-oss-120b](https://raw.githubusercontent.com/openai/gpt-oss/main/README.md) | 117 / 5.1 | 131,072 | Apache 2.0 |
| [Gemma 4](https://ai.google.dev/gemma/docs/core/model_card_4) | E2B, E4B, 26B, 31B | 128K, large ones 256K | Apache 2.0 |
| [Granite 4.1](https://research.ibm.com/blog/granite-4-1-ai-foundation-models) | 3, 8, 30 | 131,072 (8B file) | Apache 2.0 |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 35 / 3, plus 22 stored | 1 million | Apache 2.0 |
| [Olmo 3](https://allenai.org/olmo) | 7, 32 | see card | Data and code open too |
| [Apertus 1.5 70B](https://huggingface.co/swiss-ai/Apertus-v1.5-70B) | 70 | 262,144 | Apache 2.0, rules of use before the download |
| [Sarvam-105B](https://huggingface.co/sarvamai/sarvam-105b-1711) | 105 / 10.3 | 131,072 | Apache 2.0 |
| [Param2-17B](https://aikosh.indiaai.gov.in/home/models/details/param2_17b_a2_4b_thinking.html) | 17 / 2.4 | contradictory on its page | Apache 2.0 |
| [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) | 320 / 18 | see card | MIT |
| [DeepSeek V4 Pro](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) | 1,600 / 49 | 1 million | MIT |
| [Muse Spark Open](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | 816 / 42 | 1 million | Own licence |
| [Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | 2,800 / 104 | 1 million | Own licence |

"Own licence" usually means: free for your own use, but with conditions for those who sell the model as a service or become very large. Read it. ([Licences](@licences))

## Chips

Memory decides **what** fits. Bandwidth decides **how fast** one person's answer comes. [[documented]]

| Chip | Memory | Bandwidth | Power |
|---|---|---|---|
| [L40S](https://www.nvidia.com/en-us/data-center/l40s.md) | 48 GB | 0.86 TB/s | 350 W |
| [H100 SXM](https://www.nvidia.com/en-us/data-center/h100.html) | 80 GB | 3.35 TB/s | up to 700 W |
| [H200 SXM](https://www.nvidia.com/en-us/data-center/h200.md) | 141 GB | 4.8 TB/s | up to 700 W |
| [B200](https://www.nvidia.com/en-us/data-center/dgx-b200.md) | 180 GB | 8 TB/s | 1,000 W |
| [RTX PRO 6000 server](https://www.nvidia.com/en-us/data-center/rtx-pro-6000-blackwell-server-edition.md) | 96 GB | 1.6 TB/s | up to 600 W |
| [Rubin](https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72.md) (preliminary) | 288 GB | 22 TB/s | not stated |
| [AMD MI355X](https://www.amd.com/en/products/accelerators/instinct/mi350/mi355x.html) | 288 GB | 8 TB/s | 1,400 W |
| [AMD MI455X](https://www.amd.com/en/products/accelerators/instinct/mi400/mi455x.html) | 432 GB | 23.3 TB/s | not stated |
| [DGX Spark](https://docs.nvidia.com/dgx/dgx-spark/hardware.html) | 128 GB shared | 0.27 TB/s | 240 W supply |
| [Mac Studio, M5 Ultra](https://apple.com/newsroom/2026/08/apple-introduces-m6-and-m5-ultra-for-a-big-leap-in-performance-and-ai-compute) | up to 512 GB shared | up to 1.2 TB/s | |

## Renting, per GPU and hour

List prices before tax, 27 and 28 December 2026. [[documented]]

| Provider | H100 | H200 | B200 |
|---|---|---|---|
| [Runpod](https://www.runpod.io/pricing) | 4.39 dollars (PCIe 2.89) | 5.29 | 8.99 |
| [Nebius](https://nebius.com/prices.md) | 4.50 | 5.40 | 8.50 |
| [Lambda](https://lambda.com/pricing) | 4.59 | | 7.69 |
| [CoreWeave](https://coreweave.com/pricing) (an eighth of 8 GPUs) | 8.07 | 8.14 | 14.38 |
| [E2E Networks](https://www.e2enetworks.com/pricing.md), India | 379 rupees | 503 | 759 |
| [IndiaAI](https://compute.indiaai.gov.in/indiaaipricecalculator), approved users only | 153 rupees | 140 | 290.70 |

## Software

These move every week. Newest version on 27 or 28 December 2026. [[documented]]

| For running models | Version | | For building agents | Version |
|---|---|---|---|---|
| [vLLM](https://pypi.org/project/vllm/) | 0.36.0 | | [langgraph](https://pypi.org/project/langgraph/) | 1.3.6 |
| [SGLang](https://pypi.org/project/sglang/) | 1.0.1 | | [openai-agents](https://pypi.org/project/openai-agents/) | 0.30.0 |
| [TensorRT-LLM](https://pypi.org/project/tensorrt-llm/) | 1.3.0 | | [claude-agent-sdk](https://pypi.org/project/claude-agent-sdk/) | 0.2.205 |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | 1.x | | [google-adk](https://pypi.org/project/google-adk/) | 2.17.1 |
| [Ollama](https://github.com/ollama/ollama/releases) | 0.40.26 | | [agent-framework](https://pypi.org/project/agent-framework/) (Microsoft) | 1.29.0 |
| [MLX](https://pypi.org/project/mlx/) | 0.33.0 | | [pydantic-ai](https://pypi.org/project/pydantic-ai/) | 2.84.0 |
| [KServe](https://pypi.org/project/kserve/) | 0.21.0 | | [crewai](https://pypi.org/project/crewai/) | 1.15.55 |
| [llm-d](https://github.com/llm-d/llm-d/releases) | 1.1.0 | | [strands-agents](https://pypi.org/project/strands-agents/) (AWS) | 1.71.0 |
| [Dynamo](https://pypi.org/project/ai-dynamo/) | 1.8.0 | | [mcp](https://pypi.org/project/mcp/) | 2.4.1 |

**Durable execution** (a run survives a crash, see [Durable](@durable)): [temporalio](https://pypi.org/project/temporalio/) 1.38.0, [restate-sdk](https://pypi.org/project/restate-sdk/) 1.6.0, [dbos](https://pypi.org/project/dbos/) 3.9.0, [inngest](https://pypi.org/project/inngest/) 0.5.21.

Not for new projects: Hugging Face **TGI** only receives small repairs and itself recommends vLLM and SGLang. ([Notice](https://raw.githubusercontent.com/huggingface/text-generation-inference/main/README.md)) [[documented]]

## Standards

| What | State | Source |
|---|---|---|
| **MCP** | Revision 2026-07-28, now without a session on the server | [Blog](https://blog.modelcontextprotocol.io/posts/2026-07-28/) |
| **A2A** | 1.0, March 2026, since August with the Agentic AI Foundation | [AAIF](https://aaif.io/blog/a2a-joins-aaif) |
| **Agent Skills** | Open standard since December 2025, at the foundation since October 2026 | [Announcement](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) |
| **OpenTelemetry for AI** | Still "in development", names can change | [Notice](https://opentelemetry.io/docs/specs/semconv/gen-ai/index.md) |

## Rules of thumb

They stay valid when the tables above are old.

| Question | Calculation |
|---|---|
| Size of the weights | Billions of parameters × bits ÷ 8 = GB |
| KV cache per token | 2 × layers × KV heads × head size × bytes |
| Upper limit for one person's speed | Memory bandwidth ÷ GB that are read per token |
| How many answers at once | Requests per second × seconds per answer |
| Success of a chain | Success per step, to the power of the steps |
| 0 errors in n attempts | Error rate probably below 3 ÷ n |
| Cost of a GPU per million tokens | Price per hour ÷ (tokens per second × 0.0036 × utilisation) |

The [calculators](@calculator) do this for your numbers.
