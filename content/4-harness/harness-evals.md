---
title: Proving that it helps
lead: You have added a clever part to your harness. It feels better. Now comes the uncomfortable question. Is it?
---
## One thing, both versions, the same tasks

The method is as old as science:

1. A fixed set of tasks with [graders](@agent-evals).
2. Version A (old) and version B (**one** change).
3. Both do all the tasks, several times.
4. Compare **task by task**.

```python run type
import random

def simulate(tasks, runs, plus, seed=3):
    """Every task has its own difficulty. B gets `plus` on the tasks where the change matters (one in three)."""
    rng = random.Random(seed); a, b = [], []
    for t in range(tasks):
        base = rng.uniform(0.3, 0.95)
        a.append(sum(rng.random() < base for _ in range(runs)) / runs)
        b.append(sum(rng.random() < min(1, base + (plus if t % 3 == 0 else 0)) for _ in range(runs)) / runs)
    return a, b

def compare(a, b, rounds=4000, seed=1):
    """Draw the tasks again and again at random (bootstrap): in what range does the difference lie?"""
    rng = random.Random(seed); d = [y - x for x, y in zip(a, b)]; n = len(d)
    means = sorted(sum(rng.choice(d) for _ in range(n)) / n for _ in range(rounds))
    return sum(d) / n, means[int(rounds * 0.025)], means[int(rounds * 0.975)]

for tasks, runs in [(20, 1), (20, 5), (60, 5), (200, 5)]:
    diff, low, high = compare(*simulate(tasks, runs, plus=0.25))
    verdict = "helps" if low > 0 else "harms" if high < 0 else "not known"
    print(f"{tasks:>3} tasks x {runs} runs: {diff:+.1%}, between {low:+.1%} and {high:+.1%} -> {verdict}")
```

The change in this example **really** helps: by 25 points in a third of the tasks, so about 8 on average. With few tasks, you still cannot see it. This is no reason to stop, but a reason to be modest: "not known" is a result.

## Look at four numbers, not one

| Number | Why |
|---|---|
| Success, every time | Quality |
| Cost per solved task | A gain of 1 point for double the money? |
| Time | Users wait |
| Harm: something forbidden or unasked for | Must not rise, no matter what the others do |

::: case Three small changes
In spring 2026, users of Claude Code complained about falling quality. The investigation by Anthropic found three changes to the **harness**, none to the model behind the interface: a lower standard setting for thinking, an error that deleted old thoughts in every round, and a line in the prompt that limited texts to 25 words between tool calls. The last one stood for four days and measurably harmed programming. ([Postmortem](https://www.anthropic.com/research/april-23-postmortem), April 2026) [[reported]] One sentence in the prompt is a release. Treat it like one.
:::

## Beware of chance and of yourself

- **The surroundings count.** In one study, more memory for the test machines alone moved a public test by 6 points. ([Infrastructure noise](https://www.anthropic.com/research/infrastructure-noise)) [[reported]] Test A and B on the same machines, mixed, at the same time.
- **Do not peek.** Whoever tests until it looks good always finds something.
- **Keep a set aside.** 30 tasks at which you never look while improving. At the end, once: does the gain hold there too?
- **Compare with nothing.** Sometimes the version **without** the part is just as good.

```sketch w=600 h=150 alt="Tasks are split: most for improving, some for choosing, a sealed envelope only for the end."
box(14,40,300,56,'for trying out, every day',{c:'ref',fill:'ref',tc:'ink',size:18}); box(326,40,120,56,'for choosing,\nweekly',{c:'own',fill:'own',tc:'ink',size:16.5}); box(458,40,126,56,'sealed, only\nat the end',{c:'ok',fill:'ok',tc:'ink',size:16.5}); lock(521,24); text(14,130,'whoever tunes to the sealed ones has none left',{size:17,c:'soft'})
```

::: predict In real operation, how do you measure whether people really **keep** what the agent does?
---
With what remains. The company Cursor measures how much of the code written by the agent is still there after a certain time. ([Cursor](https://cursor.com/blog/continually-improving-agent-harness)) [[reported]] For mails: how much does the person change before sending? For answers to customers: do they write again within three days? What people **do** says more than a thumbs up.
:::

::: exercise A fair test
You want to know whether a [subagent](@subagents) for searching helps. Write the plan in six lines.
---
Question: does the search helper reduce cost per solved task without lowering success? A: without, B: with, everything else equal. Tasks: 60, half of them large projects, half small. 5 runs each, mixed order, same machines. Decide beforehand: accept if the cost falls by at least 15% and success is not more than 2 points worse. Look separately at large and small projects. Then the sealed set once.
:::

::: quiz B is 2 points better, the range is from -3 to +7. What do you write in the report?
- [ ] "B is better"
- [ ] "B brings nothing"
- [x] "Not decided. We need more tasks, or we decide by cost and simplicity"
---
In case of doubt, the simpler version wins. It has to be maintained.
:::

::: recap
- One change, same tasks, several runs, compare task by task.
- Give the range, not only the average.
- Quality, cost, time, harm.
- Keep a sealed set, and also test "without".
:::
