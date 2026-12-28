---
title: What an agent costs
lead: The bill of an agent grows with the square of its steps. If you know why, you can halve it in an afternoon.
---
## Why the square?

In each step, the model reads **everything** from before once more. Step 1 reads one page, step 2 two, step 30 thirty. Together: 1 + 2 + ... + 30 = 465 pages, although only 30 pages were ever written.

```sketch w=600 h=190 alt="Stairs: each step reads everything before it again. The area under the stairs is what you pay."
for(let i=0;i<10;i++) box(40+i*36,150-i*13,32,20+i*13,'',{c:'heap',fill:'heap'}); text(40,186,'step 1',{size:16,c:'soft'}); text(400,186,'step 10',{size:16,c:'soft',anchor:'end'}); text(420,60,'you pay for the area,',{size:17}); text(420,84,'not for the height',{size:17}); text(420,124,'twice the steps:',{size:17,c:'mut'}); text(420,146,'four times the area',{size:17,c:'mut'})
```

```python run type
def run_cost(steps, start=4_000, per_step=1_500, written=250, price_in=2.0, price_out=10.0, cached=0.0, keep=None):
    """Dollars per million. `cached` is the share of old text that is read from the prefix cache at a tenth of the price.
    `keep` shortens the context to this many tokens at most."""
    money, context = 0.0, start
    for _ in range(steps):
        fresh = min(per_step, context); old = context - fresh
        money += (fresh + old * (1 - cached) + old * cached * 0.1) * price_in / 1e6 + written * price_out / 1e6
        context += per_step + written
        if keep: context = min(context, keep)
    return money

for steps in [5, 10, 20, 40, 80]:
    print(f"{steps:>3} steps: {run_cost(steps):>6.2f} | with cache {run_cost(steps, cached=0.95):>5.2f} | cache and short context {run_cost(steps, cached=0.95, keep=30_000):>5.2f} dollars")
```

In this example with invented sizes, the same work of 80 steps costs many times more without a cache. This is why the company Manus calls the **hit rate of the cache** the most important number of an agent in operation: with them, 100 tokens are read for each one written. ([Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus), July 2025) [[reported]]

::: trap A shortened context breaks the cache
If you remove something at the front, everything behind it is new for the cache. So do not cut a little in every step, but rarely and then a lot. The formula above is too kind here: it does not count the broken cache. ([Compaction](@compaction))
:::

## The six levers, sorted by effect

1. **Keep the cache whole.** Fixed text at the front, never a clock time in the system prompt. ([Caching](@caching))
2. **Shorten tool results.** 200 tokens instead of 8,000, in every following step.
3. **Fewer steps.** Several searches at once, a tool that does what three did before.
4. **Limits**, so that lost runs end early. ([Stopping](@stopping))
5. **A smaller model** for simple steps, or less thinking.
6. **Waiting time**: work for the night at half the price, where the provider offers this.

## What counts: the price per finished task

```python run type
def per_success(cost, rate, person=4.0):
    """A failed run costs its money AND a person who does it by hand."""
    return cost + (1 - rate) * person

for name, cost, rate in [("small model", 0.08, 0.70), ("medium model", 0.30, 0.88), ("large model", 1.10, 0.95)]:
    print(f"{name:<14} {cost:.2f} per run, {rate:.0%} right -> {per_success(cost, rate):.2f} per task done")
```

The small model costs a quarter of the medium one per run. But if you count the person who repairs, it is almost as expensive as the **large** one, and the medium one wins. With another price for the person, another model wins. Work it out with your own numbers.

::: hand Your turn
Cost of the person: 0.50 dollars. Calculate for all three.
---
Small: 0.08 + 0.30 × 0.5 = **0.23**. Medium: 0.30 + 0.12 × 0.5 = **0.36**. Large: 1.10 + 0.05 × 0.5 = **1.13**. Now the small one wins clearly.
:::

::: predict A few runs are ten times as expensive as the average. Do you look at them first?
---
Yes. In agent systems, a small part of the runs often causes a large part of the bill: those that went in circles. They are at the same time the ones with bad results. A list "the 20 most expensive runs of yesterday" is the most useful page of your dashboard.
:::

::: exercise From real life
Anthropic states that its own programming agent costs companies about 13 dollars per developer and active day on average. ([Claude Code docs](https://code.claude.com/docs/en/costs), read on 27 December 2026) [[reported]] What would you need to know to decide whether that is cheap?
---
What it replaces or makes possible: how many minutes per day are saved, measured and not estimated. What a developer's hour costs. And how much work arises elsewhere, for example in checking. At 40 dollars per hour, 13 dollars are earned back after 20 minutes. If checking takes 30 minutes more, it is a loss.
:::

::: quiz Your agent needs 40 steps instead of 20. How do its costs change without a cache?
- [ ] They double
- [x] They become roughly four times as large
- [ ] They stay the same
---
The area under the stairs grows with the square.
:::

::: recap
- Each step reads everything again: the bill grows with the square.
- Cache first, then short results, then fewer steps.
- Count the price per finished task, including repairs.
- Look at the most expensive runs first.
:::
