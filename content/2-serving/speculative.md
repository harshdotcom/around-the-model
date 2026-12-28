---
title: Let a small model guess ahead
lead: Checking four tokens takes about as long as writing one. So let something fast guess, and let the big model only nod or shake its head.
---
## The idea

Writing is slow because of the [pipe](@speed-limit): one passage of the weights, one token. But **checking** given tokens is like reading, and reading is done for many tokens at once.

**Speculative decoding:** a small, fast model writes four tokens as a guess. The big one checks all four in a single passage. It keeps the ones it would have written itself, up to the first mistake, and adds one correct token of its own.

```sketch w=600 h=180 alt="The small model guesses: leaves, at, nine, tomorrow. The big model accepts three and replaces the fourth with sharp."
text(10,34,'small model guesses',{size:18,c:'ref'}); cells(230,12,['leaves','at','nine','today'],{cw:84,h:34,c:'ref',size:15}); text(10,94,'big model checks all',{size:18,c:'heap'}); [0,1,2].forEach(i=>tick(272+i*84,88,10)); cross(272+3*84,88,10); text(10,150,'kept',{size:18}); cells(230,128,['leaves','at','nine','sharp'],{cw:84,h:34,c:'ok',size:15})
```

The result is **exactly** what the big model alone would have written. It is not a cheaper model, only a faster way. The original paper reports two to three times the speed. ([Paper](https://arxiv.org/abs/2211.17192), 2022) [[documented]]

## When is it worth it?

It depends on how often the guess is right.

```python run type
def tokens_per_passage(right, guesses):
    """Expected tokens per passage of the big model: all accepted ones plus one of its own."""
    return sum(right ** k for k in range(guesses + 1))

def speedup(right, guesses, small_cost=0.06):
    return tokens_per_passage(right, guesses) / (1 + guesses * small_cost)

for right in [0.4, 0.7, 0.9]:
    row = [f"{speedup(right, g):.1f}x" for g in [2, 4, 8]]
    print(f"guess right {right:.0%}: 2, 4, 8 guesses -> {', '.join(row)}")
```

::: hand Check one value
Right with a chance of 0.7, two guesses. How many tokens per passage?
---
1 + 0.7 + 0.7² = 1 + 0.7 + 0.49 = **2.19**. Divided by the cost 1 + 2 × 0.06 = 1.12: about **2.0 times** as fast.
:::

Code, forms and repeated phrases are easy to guess. Free, surprising text is not.

::: predict Your server is full with 64 conversations. Does speculative decoding help here?
---
Often it does not, and can even harm. Wrong guesses are work for the bin, and in a full server someone else could have used that place. The method is for few users who want speed. vLLM's documentation also recommends it for low to medium load. ([vLLM documentation](https://docs.vllm.ai/en/stable/features/speculative_decoding/)) [[documented]]
:::

## Other guessers

You do not always need a second model. Guesses can come from the text itself (when code is being changed, most of it is repeated), or from small extra heads that were trained together with the model. Many open models of 2026 bring such heads along under the name **multi-token prediction**.

::: exercise For whom?
Which of these would you equip with it? (a) A coding assistant for three developers on one own card. (b) A nightly job that summarises 100,000 reports. (c) A voice assistant with a small model.
---
(a) Yes: few users, predictable text. (b) No: here only the total counts, and the machine is full. (c) Perhaps: the first token does not come any faster, but the first five words do. Measure.
:::

::: quiz The small model is bad and nearly always guesses wrong. What happens to the quality of the text?
- [x] Nothing. It only gets slower
- [ ] It gets worse
- [ ] It gets better
---
The big model has the last word on every token.
:::

::: recap
- Guess with something cheap, check many tokens in one passage.
- The result is the same as without guessing.
- It helps with few users and predictable text.
- Under full load, it often does not.
:::
