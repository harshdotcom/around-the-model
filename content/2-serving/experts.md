---
title: A big model of which only a small part works
lead: Nearly all large open models of 2026 are mixtures of experts. They need the memory of a giant and have the speed of a dwarf. That changes what you should buy.
---
## Specialists behind a doorman

In a normal ("dense") model, each token passes through all weights. In a **mixture of experts** (MoE), part of each layer is split into many small networks, the **experts**. A small **router** chooses a few of them for each token, for example 8 of 128. The others rest.

```sketch w=600 h=200 alt="A token reaches a router. Of twelve experts, two light up. The others are asleep but still occupy memory."
box(10,70,80,50,'token',{c:'heap',fill:'heap',tc:'ink'}); arrow([94,95],[126,95]); box(130,70,80,50,'router',{c:'ref',fill:'ref',tc:'ink',size:18}); for(let i=0;i<12;i++){const on=i==2||i==9; box(270+(i%6)*52,40+Math.floor(i/6)*62,44,48,'',{c:on?'ok':'dim',fill:on?'ok':undefined,dash:!on})} arrow([214,84],[370,62],{c:'ok'}); arrow([214,106],[422,130],{c:'ok'}); text(270,182,'2 work, 12 occupy memory',{size:18,c:'soft'})
```

(The experts are not specialists for "law" or "cooking". What they specialise in has grown during training and is hard to describe.)

So such a model has **two** sizes:

| Model | All | Active | Licence |
|---|---|---|---|
| [gpt-oss-120b](https://raw.githubusercontent.com/openai/gpt-oss/main/README.md) | 117B | 5.1B | Apache 2.0 |
| [Sarvam-105B](https://huggingface.co/sarvamai/sarvam-105b) | 106B | 10.3B | Apache 2.0 |
| [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) | 320B | 18B | MIT |
| [DeepSeek-V4-Pro](https://huggingface.co/papers/2606.19348.md) | 1.6T | 49B | MIT |

::: idea Two numbers, two questions
**All** parameters answer: does it fit? **Active** parameters answer: how fast can it write?
:::

::: hand gpt-oss-120b on one card
117 billion at about 4.25 bits, 5.1 active. Card: 80 GB, 3,350 GB/s. Does it fit, and what is the speed limit?
---
117 × 4.25 / 8 = **62 GB**, it fits, with 18 GB to spare. Active: 5.1 × 4.25 / 8 = 2.7 GB. 3,350 / 2.7 = about **1,240 tokens per second** as the limit. In reality much less, because at such speeds other things become the bottleneck. A dense model of the same size: 54.
:::

```python run type
def memory(all_b, bits): return all_b * bits / 8
def limit(active_b, bits, bandwidth): return bandwidth / (active_b * bits / 8)

for name, all_b, active, bits in [("gpt-oss-120b", 117, 5.1, 4.25), ("Sarvam-105B", 106, 10.3, 8), ("dense 117B", 117, 117, 4.25)]:
    print(f"{name:<14}{memory(all_b, bits):>6.0f} GB, limit {limit(active, bits, 3350):>5.0f} tokens/s on 3,350 GB/s")
```

## What changes for you

- **Memory becomes the bottleneck**, computing less so. Machines with much, moderately fast memory suddenly make sense: a Mac with 128 GB can run a model it would crawl with if it were dense.
- **A single user is served fast**, even on simple hardware.
- **Batching works less well.** 50 conversations need different experts, so nearly all have to be fetched after all. The gain from company is smaller than with a dense model.
- **Spreading over several cards** is harder: popular experts are overloaded while others wait.

::: predict You have a Mac with 32 GB. A friend recommends an MoE model "with only 3 billion active, it will fly". What do you ask?
---
"How many in total?" If it is 35 billion, it needs about 20 GB at 4.5 bits, and just fits. If it is 300 billion, it will not even load, however few are active.
:::

::: exercise Dense or MoE?
A task for 2,000 users at once, steady load, eight large cards. Another for one engineer with a workstation. Which kind of model for whom?
---
For the engineer clearly MoE: one conversation, few active weights, fast. For the 2,000, both are possible. There the total memory is spread over several cards anyway, and only a measurement of throughput with your lengths decides.
:::

::: quiz A model has 400B parameters, 20B active, at 8 bits. How much memory do the weights need?
- [ ] 20 GB
- [x] 400 GB
- [ ] 420 GB
---
Nobody knows in advance which experts the next token needs. So all of them must be ready.
:::

::: recap
- Only a few experts work per token, but all must be in memory.
- All parameters decide about size, active ones about speed.
- Ideal for few users with much memory.
- Company helps less than with dense models.
:::
