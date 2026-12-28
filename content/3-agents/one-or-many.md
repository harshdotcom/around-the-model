---
title: One agent or many?
lead: A team of agents looks impressive in a drawing. Measurements show that it helps with some tasks by 80%, and harms others by up to 70%. The difference can be recognised beforehand.
---
## Two results from the same study

Google Research compared 180 configurations in January 2026: a single agent against four ways to form a team, on four kinds of tasks. ([Google Research](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/)) [[reported]]

- **Analysing finances** (parts can be done independently): a team with a boss was about **81% better**.
- **Planning step by step** (each step builds on the last): **every** form of team was **39 to 70% worse**.

```sketch w=600 h=190 alt="Bars around a zero line: plus 81 percent for tasks which can be divided, minus 39 to minus 70 percent for tasks where each step builds on the last."
line(210,20,210,160,{c:'soft'}); text(210,184,'one agent = 0',{size:16,c:'soft',anchor:'middle'}); box(210,30,240,40,'+81%',{c:'ok',fill:'ok',tc:'ink'}); text(462,56,'can be divided',{size:17}); box(2,100,208,40,'-70% to -39%',{c:'mut',fill:'mut',tc:'ink'}); text(222,126,'each step builds on the last',{size:17})
```

A second number from the study: errors were amplified **17 times** when the agents worked side by side without a boss, and 4 times with one. In a team, one false sentence travels.

## Why does a team lose?

Because every action contains **silent decisions**. Agent A builds the background of a game and chooses a comic style. Agent B builds the figure and chooses a realistic one. Both did good work. Together it is rubbish. The company Cognition used such an example in 2025 to warn against teams. ([Do not build multi-agents](https://cognition.com/blog/dont-build-multi-agents)) [[assessed]] Less than a year later, it added what does work for them: many may **read and think**, but **only one writes**. ([Update](https://cognition.com/blog/multi-agents-working), April 2026) [[reported]]

::: idea Many read, one writes
This is the best short rule for teams of agents. Research, checking and proposing can be shared out. Changing the common result stays with one.
:::

## The test

```python run type
def team_or_one(independent, reads_much, shared_result, minutes_matter):
    """0 to 10 for: parts independent? very much to read? all change the same thing? is speed important?"""
    points = independent * 2 + reads_much * 1.5 + minutes_matter * 0.5 - shared_result * 2
    if points >= 18: return points, "team: a boss, helpers read, one writes"
    if points >= 10: return points, "one agent, with a helper for large searches"
    return points, "one agent"

cases = {"compare 12 suppliers": (9, 8, 1, 6), "repair a bug": (2, 5, 9, 4),
         "read 400 contracts for one clause": (10, 10, 1, 5), "write a speech": (1, 3, 10, 2),
         "find the cause of an outage": (6, 8, 1, 10)}
for name, c in cases.items():
    points, text = team_or_one(*c)
    print(f"{name:<36}{points:>6.1f}  {text}")
```

The numbers in this function are **my rule of thumb, not a measurement**. Its use: it forces you to answer the four questions separately.

::: hand What does the team cost?
One agent: 60,000 tokens read, 5,000 written, at 2 dollars and 10 dollars per million. A team: four times as much for 5 helpers and the boss. By how much must the result be better?
---
One: 0.12 + 0.05 = **0.17 dollars**. Team: **0.68 dollars**. The difference of 51 cents is trivial if the answer decides about a contract, and ruinous for 100,000 customer questions a day (51,000 dollars). So the question is always: what is a **better** answer worth here?
:::

::: predict A colleague shows a drawing: "CEO agent, CTO agent, designer agent, tester agent." What do you ask first?
---
"What does each of them know that the others do not, and what can each do that the others cannot?" If the answer is only a different title in the prompt, then it is one agent with four costumes. Useful differences: other **tools**, other **rights**, a **clean context**, another **model**. A tester with a clean context is useful. A "CEO" is usually not.
:::

::: exercise Before the team
You think your agent needs a team because its context gets too full. Which three simpler things do you try first?
---
1. Shorter [tool results](@tool-results). 2. [Notes](@notes) in files instead of everything in the context. 3. One single [helper](@subagents) for the large search, which returns half a page. In most cases, that is enough.
:::

::: quiz Which task gains most from several agents?
- [ ] Writing a novel together
- [x] Checking 40 suppliers for the same ten points
- [ ] Changing one function in a program
---
Independent parts, much to read, one common form for the results.
:::

::: recap
- Independent parts gain, dependent ones lose, and by a lot.
- Many read, one writes.
- Different titles are not different abilities.
- First shorter results, notes and a single helper.
:::
