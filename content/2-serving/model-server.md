---
title: A model server for many
lead: Ollama serves you. vLLM serves a company. One command, and you can now explain every word in it.
---
> The server commands here were **not run** on this site's test machine, which has no graphics card. They were checked against the source and documentation of vLLM 0.36, December 2026. The Python examples were run.

## The usual engines, December 2026

| Program | For | State |
|---|---|---|
| [vLLM](https://pypi.org/project/vllm/) | Many users on graphics cards. The most widespread | 0.36.0, a new version every two to three weeks |
| [SGLang](https://www.lmsys.org/blog/2026-12-04-sglang-v1) | The same field, strong with shared beginnings | 1.0 since December |
| [TensorRT-LLM](https://nvidia.github.io/TensorRT-LLM/1.3.0/release-notes.html) | NVIDIA only, fast | 1.3 |
| [llama.cpp](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/README.md) | Laptops, Macs, small servers | 1.x since November |
| [Text Generation Inference](https://raw.githubusercontent.com/huggingface/text-generation-inference/main/README.md) | | Only maintained. Do not start new projects with it |

[[documented]] Many tutorials still recommend the last one. The date of a tutorial is as important as its content.

## The command, word by word

```sh plain
$ vllm serve ibm-granite/granite-4.1-8b \
    --max-model-len 16384 \
    --gpu-memory-utilization 0.90 \
    --max-num-seqs 64 \
    --tensor-parallel-size 1 \
    --api-key "$MODEL_KEY"
```

| Setting | What it is | Lesson |
|---|---|---|
| `--max-model-len` | The longest conversation, input **plus** output | [Cache](@kv-cache) |
| `--gpu-memory-utilization` | Share of the card it may take | [Sizing](@sizing) |
| `--max-num-seqs` | Seats on the bus | [Batching](@batching) |
| `--tensor-parallel-size` | Number of slices | [Many cards](@many-gpus) |
| `--api-key` | A key that callers must send | see below |

Sharing the same beginning (prefix cache) is on by default. If the model is to call tools, you need `--enable-auto-tool-choice` **and** the `--tool-call-parser` that fits the model, otherwise the server does not start. ([Documentation](https://docs.vllm.ai/en/stable/cli/serve/)) [[documented]]

::: predict You set `--max-model-len` to 131072 "to be on the safe side", although nobody sends more than 6,000 tokens. What can go wrong?
---
One single visitor with a gigantic text can now occupy the memory of twenty others and make everybody wait. A limit is also protection. Set it a little above what you really need.
:::

::: trap The key does not guard everything
vLLM's documentation warns that `--api-key` protects only certain addresses. Others, among them the measurements under `/metrics` and one address with full access to the model, stay open. So never put such a server directly on the internet. In front of it belongs a [front door](@reference-design) that lets only certain addresses through.
:::

## Read the instruments

The server tells you how it feels, under the address `/metrics`, as simple text. The most important ones:

| Name | Question |
|---|---|
| `vllm:num_requests_running`, `vllm:num_requests_waiting` | How many are riding, how many stand at the stop? |
| `vllm:kv_cache_usage_perc` | How full is the cache? 1 means 100% |
| `vllm:time_to_first_token_seconds` | Waiting time |
| `vllm:inter_token_latency_seconds` | Flow of the text |
| `vllm:prefix_cache_hits` / `vllm:prefix_cache_queries` | Does sharing work? |
| `vllm:num_preemptions` | Has anybody been thrown out? Should be 0 |

([List](https://docs.vllm.ai/en/stable/usage/metrics/)) [[documented]] Waiting times come as a **histogram**: counters for "at most 0.1 s", "at most 0.5 s" and so on. So you can compute percentiles from them:

```python run type
text = """vllm:time_to_first_token_seconds_bucket{le="0.25"} 610
vllm:time_to_first_token_seconds_bucket{le="0.5"} 900
vllm:time_to_first_token_seconds_bucket{le="1.0"} 960
vllm:time_to_first_token_seconds_bucket{le="2.5"} 991
vllm:time_to_first_token_seconds_bucket{le="+Inf"} 1000"""

buckets = [(float(line.split('"')[1].replace("+Inf", "inf")), int(line.split()[-1])) for line in text.splitlines()]

def percentile(p):
    goal, lower, before = buckets[-1][1] * p, 0.0, 0
    for upper, count in buckets:
        if count >= goal:
            if upper == float("inf"):
                return f"more than {lower}"
            return f"about {lower + (upper - lower) * (goal - before) / (count - before):.2f}"
        lower, before = upper, count

for p in [0.5, 0.95, 0.995]:
    print(f"p{p * 100:g}: {percentile(p)} s")
```

The text above is an invented example in the real format.

::: exercise The diagnosis
Running 64, waiting 0, cache 35%, first token 0.2 s. An hour later: running 21, waiting 40, cache 99%, first token 9 s. What happened?
---
Someone sends very long texts. The memory for the cache is full, so only 21 instead of 64 fit, and the rest queue up. The seats (64) are not the bottleneck. Remedy: a limit for the length, a separate server for long texts, or more memory.
:::

::: quiz Which instrument first shows that you need a second server?
- [ ] The temperature of the card
- [x] The number of waiting requests, if it stays above zero
- [ ] The load of the graphics processor in percent
---
The load of the card shows 100% even with few users, because it is always calculating something. The queue is honest.
:::

::: recap
- Every setting is one of the ideas from the last lessons.
- Limit length and seats on purpose.
- The key alone does not protect. A front door does.
- Queue, cache, first token, flow, thrown out: five instruments.
:::
