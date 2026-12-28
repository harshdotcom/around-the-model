---
title: Why the same question gives different answers
lead: The model gives probabilities. Somebody has to pick. How that is done decides whether you get the same answer twice, and what "a test" can even mean.
---
## Picking a token

If the probabilities are nine 60%, six 30%, noon 10%, there are two ways to go on:

- **Always take the largest.** This is called **greedy**. Safe, sometimes dull.
- **Roll a die** with these probabilities. This is **sampling**. "Six" will come out three times in ten.

A number called **temperature** makes the die flatter or steeper. Low: the favourite nearly always wins. High: unlikely tokens get a chance.

```python run type
import math, random
random.seed(1)
scores = {"nine": 2.0, "six": 1.3, "noon": 0.2, "banana": -4.0}

def chances(temperature):
    parts = {w: math.exp(s / temperature) for w, s in scores.items()}
    total = sum(parts.values())
    return {w: p / total for w, p in parts.items()}

for t in [0.3, 1.0, 2.0]:
    c = chances(t)
    picks = random.choices(list(c), list(c.values()), k=10)
    print(f"temperature {t}:", {w: f"{p:.0%}" for w, p in c.items()})
    print("   ten picks:", " ".join(picks))
```

::: predict At temperature 2.0, "banana" has only a small chance per token. Is that harmless in an answer of 1,000 tokens?
---
No. A small chance per token becomes nearly certain over a thousand tokens: 1 − 0.98¹⁰⁰⁰ is practically 1. And after one strange token, the model continues **from there**. Servers therefore cut off the unlikely end of the list before they roll (settings named top-p and top-k).
:::

## Even greedy is not always the same

You would expect identical answers at temperature zero. Often you get them, sometimes not. Large servers calculate many requests together, and the order of additions depends on who else is asking. With rounded numbers, the order of an addition matters:

```python run
print((0.1 + 0.2) + 0.3 == 0.1 + (0.2 + 0.3))
print((0.1 + 0.2) + 0.3, 0.1 + (0.2 + 0.3))
```

If two tokens are almost equally likely, such a tiny difference decides, and the texts part ways.

Some vendors no longer let you set the temperature at all. Anthropic's guide for Claude Opus 5.6 tells you to leave the setting out, because sending it can return an error, and to steer the model with the prompt instead. ([Migration guide](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide)) [[documented]] So build your system for answers that vary.

## What this means for a system

1. **One test run proves little.** Run important tests several times and count. ([Statistics for tests](@eval-statistics))
2. **Never compare the text of answers.** Compare what matters: the number, the order, the changed file.
3. **Retrying can help.** A second try is a new roll of the die. For the same reason, a success may be luck.
4. **Store the answer** if you need the same one again. Do not hope to generate it twice.

::: exercise Vote
A model answers a yes-or-no question correctly in 70% of the tries, and the tries are independent. You ask three times and take the majority. How often are you right?
---
Three right: 0.7³ = 0.343. Exactly two right: 3 × 0.7² × 0.3 = 0.441. Together **78.4%**, for three times the money. In practice it helps less, because the tries are not independent: a model that misunderstands the question misunderstands it three times.
:::

::: quiz You need a program's output to be the same every time. What do you do?
- [ ] Set the temperature to zero and trust it
- [x] Let the model produce it once, check it, and store the result
- [ ] Ask the model to be consistent
---
A stored result is the same tomorrow, also after the vendor has changed the model.
:::

::: recap
- The model gives chances, and a separate step picks.
- Temperature flattens or sharpens them. Not every model offers it any more.
- Identical answers are not guaranteed, not even with greedy picking.
- Test several times, compare meaning and not wording, store what must stay.
:::
