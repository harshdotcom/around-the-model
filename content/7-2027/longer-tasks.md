---
title: Longer and longer tasks
lead: "\"Agents can now work for 27 hours.\" This sentence was in many reports. It is wrong. What was measured is something else, and more useful."
---
## What was really measured

The organisation METR gives agents tasks for which it is known, or estimated, how long a **skilled person** needs. Then it looks for the length at which the agent succeeds in **half** of the cases. This is called the **50% time horizon**.

- Beginning of 2025: about 1 hour.
- November 2026: up to **27 hours**, on the tasks whose results can be checked automatically. ([METR](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)) [[documented]]

So: "a task for which a professional needs 27 hours is solved by the best agent in one of two attempts". It does **not** say that the agent works for 27 hours, and not that you can rely on it.

```sketch w=600 h=210 alt="A falling curve: short tasks are nearly always solved, long ones rarely. At 50 percent the published horizon is read off. At 95 percent the horizon is much shorter."
arrow([60,170],[580,170],{c:'soft'}); arrow([60,170],[60,14],{c:'soft'}); shape('path',['M64 26 C220 30 300 60 360 98 C430 140 500 156 570 160'],{c:'heap',sw:3}); line(60,98,360,98,{c:'own',dash:true}); line(360,98,360,170,{c:'own',dash:true}); line(60,36,196,36,{c:'ok',dash:true}); line(196,36,196,170,{c:'ok',dash:true}); text(368,92,'50%: this is reported',{size:16.5,c:'own'}); text(240,34,'95%: this is what you need',{size:16.5,c:'ok'}); text(196,194,'much shorter',{size:16,c:'ok',anchor:'middle'}); text(560,194,'length of the task',{size:16,c:'soft',anchor:'end'})
```

## From 50% to "I can rely on it"

How much shorter is the horizon if you demand 95%? This depends on how steep the curve is. A thought model:

```python run type
import math
def success(hours, h50, steep):                       # a smooth curve on a scale where each step doubles the time
    return 1 / (1 + math.exp(steep * math.log2(hours / h50)))
def horizon(p, h50, steep): return h50 * 2 ** (math.log(1 / p - 1) / steep)

for steep in (0.5, 0.7, 1.0):
    print(f"steepness {steep}: 50% at 27 h, 80% at {horizon(.8, 27, steep):>5.1f} h, 95% at {horizon(.95, 27, steep) * 60:>5.0f} min")
```

With a flat curve, 27 hours at 50% become less than half an hour at 95%. The steepness here is my assumption, not a measured value. But the direction is general, and it explains why the reports and your experience do not fit together.

## METR's own warnings

The report names them itself. [[documented]] That is why it is a good source:

- Only **9%** of the time estimates are based directly on people who really did the tasks.
- Some tasks could resemble the training environments of the models.
- Some models found **tricks** instead of solutions. These attempts counted as zero.
- Agents "appear to have worse judgment than human experts".

If you simply extend the line, you get 200 hours in July 2027. [[forecast]] METR itself calls this "naive extrapolation".

## What this means for what you build

Longer runs change the difficulty. No longer "can it do the step?", but:

| Longer run means | What you need |
|---|---|
| A mistake at hour 2 is noticed at hour 20 | [Checks](@verification) in between, not at the end |
| The context overflows many times | [Files as memory](@notes), good [handovers](@long-runs) |
| Machine restarts, login expires | [Durable state](@durable) |
| Nobody watches | [Budgets](@stopping), stop button, [permission rules](@permissions) |
| One failure costs 40 dollars instead of 40 cents | Test early whether the path is right |

```python run type
def cost_until_success(p_step, steps, price, check_every):
    """Expected cost, if after each block of steps it is checked, and a wrong block is repeated."""
    blocks = steps / check_every
    ok = p_step ** check_every
    return blocks * check_every * price / ok
for every in (200, 50, 20, 5):
    print(f"200 steps, checked every {every:>3}: {cost_until_success(0.99, 200, 0.05, every):>7.2f} dollars")
```

At 99% per step, checking every 20 steps instead of only at the end makes it about six times cheaper. (The checks themselves are counted as free here. In reality, there is a best distance.)

::: predict In 2027, an agent will manage tasks of 200 hours with 50% success. Which jobs disappear, and what becomes more valuable?
---
Careful with the first half: it is a forecast on a forecast. What can be said: the more work is done by machines, the more valuable become the things around it: stating the task so clearly that it can be checked, recognising a wrong result, deciding what should be done at all. These are the skills that this course has practised from the first lesson on.
:::

::: exercise Your own horizon
Take 12 real tasks of yours: four of about 10 minutes, four of an hour, four of a day. Give each to an agent once. Where are you at 50%, where at 95%?
---
With 12 tasks you only get a rough picture, but **your** picture. Many find: at short tasks 4 of 4, at one hour 2 or 3, at a day 1. And they find that the failures at a day do not look like failures. Write down how long it took you to notice.
:::

::: quiz What does "a 50% horizon of 27 hours" mean?
- [ ] The agent works 27 hours without a break
- [ ] Half of all work is done by agents
- [x] Tasks for which a professional needs about 27 hours succeed in about half of the attempts
---
How long the agent itself needs is a different question. Often it is much faster.
:::

::: recap
- The horizon measures the length of tasks for people, at 50%.
- For 95%, it is very much shorter.
- Longer runs need checks in between, files, durable state.
- Measure your own horizon with your own tasks.
:::
