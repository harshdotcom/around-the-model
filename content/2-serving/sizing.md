---
title: Size a server from a sentence
lead: "We need an assistant for 300 employees, on our own machine." Turn this sentence into a number of graphics cards, step by step, on one sheet of paper.
---
## The task

An insurance company in Nagpur, 300 employees. Texts must not leave the house. The assistant answers questions about contracts, in English, Hindi and Marathi.

The model has already passed the [sieves](@choose-model): a mixture of experts with 105 billion parameters, 10.3 billion active. We take it at 8 bits.

::: hand Step 1: weights
How many GB?
---
About **106 GB**. (The maker counts 106 billion.) So it needs more than one card with 80 GB. One with 141 or 180 would hold it.
:::

::: hand Step 2: how many at once?
300 employees, each 12 questions a day, 25% in the busiest hour, one answer takes 12 seconds. [Little](@queues): how many at the same time?
---
300 × 12 × 0.25 = 900 per hour = 0.25 per second. × 12 s = **3 on average**. With random crowds plan for **10**.
:::

Surprised? Three. This is why a single good card is enough for many companies.

::: hand Step 3: the cache
8,000 tokens per question (contract and rules), 600 for the answer. This model compresses its cache in an unusual way, so the simple formula does not apply. Take 60 KiB per token as a **careful assumption**, until you have measured it.
---
8,600 × 61,440 bytes = 0.53 GB per conversation. × 10 = **5.3 GB**.
:::

**Step 4, the sum.** 106 + 5.3 + 5 GB for the program = 117 GB. Fill a card to at most 90%: 117 / 0.9 = **130 GB**. One H200 (141 GB) is just enough, one B200 (180 GB) comfortably.

**Step 5, speed.** Limit for one user on an H200: 4,800 / 10.3 = 466 tokens per second. In reality perhaps a quarter of that, with ten users less. For reading along, 20 are enough. Fine.

**Step 6, failure.** One card can break. Is half a day without the assistant acceptable? Here yes, with the old way as a replacement. So one card, and a written plan. For a hospital, the answer would be: two.

```python run type
import math

def size(weights_gb, chats, tokens, kib_per_token, program_gb=5, fill=0.9):
    cache = chats * tokens * kib_per_token * 1024 / 1e9
    return weights_gb + cache + program_gb, (weights_gb + cache + program_gb) / fill

cards = {"H100": 80, "H200": 141, "B200": 180, "RTX PRO 6000": 96}
for label, args in [("as planned", (106, 10, 8600, 60)), ("30 at once", (106, 30, 8600, 60)), ("contracts of 100,000 tokens", (106, 10, 100_000, 60)), ("4.5 bits instead", (60, 10, 8600, 60))]:
    used, need = size(*args)
    print(f"{label:<28}{used:>5.0f} GB used, need {need:>4.0f}:", ", ".join(f"{math.ceil(need / gb)} x {n}" for n, gb in cards.items()))
```

(For [slices](@many-gpus), round 3 up to 4.) Now you know the sensitive point: not the number of people, but the **length of the texts**. Before anybody buys, count the tokens of 100 real contracts.

## Check against the maker

The maker of a real model of this kind, Sarvam-105B, says it was tested on **one** B200 with 128,000 tokens of context, and on **one** RTX PRO 6000 with 96 GB and 50,000. ([Model card](https://huggingface.co/sarvamai/sarvam-105b-1711)) [[reported]] Our plan is in the same region. With 96 GB it must have used fewer bits than our 8. If your sum and the maker's differ by a factor of three, one of you has a different assumption. Find it before you pay.

::: predict The management asks: "Why not take the smaller model at 30 billion? It would run on a cheaper card." What do you answer?
---
"If it passes our 50 tasks, yes, please." The size of the model is not a value in itself. Sizing starts only after the test. A model that is good enough and four times smaller saves money every hour.
:::

::: exercise Your turn
A call centre: 80 people, each needs a summary after every call. 10 calls per hour each. 3,000 tokens in, 250 out, 5 seconds per summary. Model: dense, 8B at 16 bits, 160 KiB per token. How many at once, and which card?
---
80 × 10 = 800 per hour = 0.22 per second × 5 s = **1.1 on average**, plan for 5. Weights 16 GB. Cache: 3,250 × 163,840 × 5 = 2.7 GB. Program 3 GB. Sum 21.7, / 0.9 = **24 GB**. A card with 48 GB is generous. A summary does not have to be there within the second: with a queue, even less is enough.
:::

::: quiz What is the most common mistake in sizing?
- [ ] Forgetting the electricity
- [x] Computing with the number of employees instead of the number who ask at the same moment
- [ ] Choosing too small a model
---
300 employees are 3 simultaneous answers. Whoever multiplies by 300 buys a hundred times too much.
:::

::: recap
- Weights, people at the same time, cache, program, then divide by 0.9.
- Few hundred employees are few simultaneous answers.
- The length of the texts is often the most sensitive number.
- Compare your result with what the maker says.
:::
