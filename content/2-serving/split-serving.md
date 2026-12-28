---
title: Reading here, writing there
lead: Reading and writing disturb each other on the same card. The largest services therefore separate them. Learn when that is worth it, and when it is only complicated.
---
## The conflict

From [Read fast, write slowly](@prefill-decode): reading needs computing power, writing needs memory bandwidth. On one card, a long new text blocks everybody who is writing at the moment.

**Prefill/decode disaggregation** uses separate machines: one group reads and builds the KV cache, sends it over, and the other group writes.

```sketch w=600 h=170 alt="Requests go to the reading group, which passes the finished cache over a fast network to the writing group."
box(10,50,90,60,'requests',{c:'soft',tc:'ink',size:18}); arrow([104,80],[136,80]); box(140,34,140,90,'reading\ncomputing power',{c:'ref',fill:'ref',tc:'ink',size:16}); arrow([284,80],[376,80],{c:'own',label:'KV cache',size:17}); box(380,34,140,90,'writing\nbandwidth',{c:'heap',fill:'heap',tc:'ink',size:17}); arrow([524,80],[560,80]); text(10,156,'the cache must travel: a very fast network is needed',{size:17,c:'soft'})
```

::: hand How large is the package?
Granite's shape: 160 KiB per token. A text of 20,000 tokens. How large is the cache, and how long does it travel at 10 gigabytes per second? At 1 gigabyte per second?
---
163,840 × 20,000 = **3.3 GB**. At 10 GB/s: 0.33 s. At 1 GB/s: **3.3 s**, longer than the reading itself. Without a very fast network, the idea is dead.
:::

## What it brings, honestly

The papers report large numbers: DistServe up to 7.4 times as many requests within the promised times, Mooncake 75% more requests in the real service of Kimi. ([DistServe](https://arxiv.org/abs/2401.09670), [Mooncake](https://arxiv.org/abs/2407.00079)) [[documented]]

But read carefully: more requests **within the promise**. vLLM's own documentation calls the feature experimental and says clearly that it does **not** increase throughput. What you gain is control: you can set the time to the first token and the time between tokens independently of each other. ([vLLM documentation](https://docs.vllm.ai/en/stable/features/disagg_prefill/)) [[documented]]

```python run type
def worst_pause(read_tokens, read_speed, step_ms, split):
    """How long does the text on other screens stand still when a long input arrives?"""
    return step_ms if split else step_ms + read_tokens / read_speed * 1000

for tokens in [1_000, 20_000, 100_000]:
    print(f"{tokens:>7} tokens arrive: together {worst_pause(tokens, 8000, 25, False):>7.0f} ms, split {worst_pause(tokens, 8000, 25, True):.0f} ms")
print("in pieces of 2,000 tokens:", worst_pause(2_000, 8000, 25, False), "ms")
```

The last line shows the simple alternative: cut the reading into **pieces** and mix them between the writing steps. Every modern server can do that. For most companies, it is enough.

::: idea First the simple things
1. Prefix cache on, and prompts built for it. 2. Reading in pieces. 3. Long and short requests on different copies. 4. Only then split, if you have dozens of cards, strict promises for both times, and a fast network.
:::

::: predict Your inputs are long in the morning (reports) and short in the evening (chat). You have split four cards into two and two. What happens?
---
In the morning the reading group is overloaded while the writing group sleeps, in the evening the other way round. The division has to move with the load. That is what programs such as [NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo/releases) and [llm-d](https://github.com/llm-d/llm-d/releases) are for. One more system to run.
:::

::: exercise A question for the seller
A provider advertises "disaggregated serving, 5 times more efficient". What two questions do you ask?
---
"Five times what: total tokens, or requests within a promised time, and which times were promised?" And: "Compared with what: a server with chunked prefill and prefix caching switched on?"
:::

::: quiz What is the main gain of splitting?
- [ ] Less memory
- [x] Time to first token and time between tokens can be controlled separately
- [ ] Better answers
---
It is a tool for strict promises at a large scale.
:::

::: recap
- Reading and writing want different machines and disturb each other.
- Splitting sends the cache over a very fast network.
- It gives control over the two times, not free throughput.
- Try prefix cache and reading in pieces first.
:::
