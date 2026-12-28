---
title: Is 84% better than 80%?
lead: With fifty tasks: you cannot know. A few lines of statistics save you from celebrating luck.
---
## Throw the same dice again

Run the same system twice on the same tasks, and you may get 80% and then 86%. Nothing changed. The answers vary, and which tasks you happened to choose varies too.

How large is the wobble? For a share like 80% of n tasks there is a simple formula: the uncertainty (95%) is about **2 × √(p × (1 − p) / n)**.

::: hand Fifty tasks
p = 0.8, n = 50. How far up and down?
---
√(0.8 × 0.2 / 50) = √0.0032 = 0.0566. Times 2: **± 11 percentage points**. So "80%" means "somewhere between 69 and 91".
:::

```python run type
import math

def wobble(p, n):
    return 2 * math.sqrt(p * (1 - p) / n)

for n in [20, 50, 200, 1000]:
    print(f"{n:>5} tasks: 80% ± {wobble(0.8, n):.0%}")
print("tasks needed to see 4 points:", round(0.8 * 0.2 * (2 / 0.04) ** 2))
```

::: predict Do you really need 400 tasks and more for every small decision?
---
No, if you compare **the same tasks** in pairs. Then you look only at the tasks in which the two versions differ. That is much more sensitive.
:::

## Compare in pairs

Version B wins 9 tasks that A lost, and loses 3 that A won. All others are equal. If both were equally good, each of the 12 differences would be a coin toss. How often do 12 coins show 9 or more heads?

```python run type
from math import comb

def luck(wins, losses):
    n = wins + losses
    return min(1.0, 2 * sum(comb(n, k) for k in range(max(wins, losses), n + 1)) / 2 ** n)

for wins, losses in [(9, 3), (12, 2), (5, 3), (20, 8)]:
    print(f"B wins {wins:>2}, loses {losses}: could be luck with a chance of {luck(wins, losses):.0%}")
```

A common habit is to take a difference seriously when luck explains it with a chance of less than 5%. 9 to 3 looks convincing, and is not quite.

## Once is not always

For an agent that acts, two different questions matter:

- Does it succeed **at least once** in k tries? (pass@k) Good for a tool where a person picks the best.
- Does it succeed **every time** in k tries? (pass^k) That is what a customer needs.

```python run
p = 0.75
for k in [1, 3, 10]:
    print(f"{k:>2} tries: at least once {1 - (1 - p) ** k:.0%}, every time {p ** k:.0%}")
```

The same system can truthfully be called "98% successful" and "42% reliable". Always ask which one is meant.

::: trap The machine wobbles too
Anthropic measured that the amount of memory and processing power alone changed the result of a well-known agent test by 6 percentage points. It advises distrusting any lead under 3 points unless the set-ups match. ([Infrastructure noise](https://www.anthropic.com/research/infrastructure-noise), February 2026) [[documented]]
:::

::: exercise Judge the headline
"Our new version reaches 71% instead of 67% on 100 tasks!" What would you want to know?
---
Were the tasks the same, and how many went from right to wrong as well as from wrong to right? How often was each version run? On 100 different tasks the wobble is ± 9 points, so the sentence alone says nothing. In pairs, 6 wins against 2 losses could be luck too (29%).
:::

::: quiz What makes a comparison more sensitive without new tasks?
- [ ] Showing more decimals
- [x] Running both versions on the same tasks and counting only the differences
- [ ] Leaving out the difficult tasks
---
And several runs per task, so that you see how steady each version is.
:::

::: recap
- 50 tasks wobble by about 11 points.
- Compare pairs on the same tasks, and ask how likely luck is.
- "At least once" and "every time" are very different promises.
- Keep the machine the same as well.
:::
