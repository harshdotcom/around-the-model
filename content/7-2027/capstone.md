---
title: Your final project
lead: "Six weeks, one system, everything from this course. At the end, something is running that somebody really uses, and you can explain every decision."
---
## Choose

Take a task from your list in [Why projects fail](@adoption): frequent, short, checkable, harmless. Three suggestions, if you have none:

1. **Library helper**: answers questions from 50 to 500 of your own documents, with sources.
2. **Repair agent**: takes an error message and a small repository, and proposes a tested correction.
3. **Inbox helper**: sorts messages, drafts answers, sends nothing itself.

## The way

```sketch w=600 h=210 alt="Six weeks as steps: task and tests, simplest version, harness, walls, deploy, prove."
[['1','tests','own'],['2','simplest','ref'],['3','harness','heap'],['4','walls','mut'],['5','deploy','ok'],['6','prove','ok']].forEach(([n,t,c],i)=>{box(10+i*97,150-i*24,92,46+i*24,n,{c,fill:c,tc:'ink',size:24}); text(56+i*97,140-i*24,t,{size:15,c,anchor:'middle'})})
```

| Week | What you do | Finished when |
|---|---|---|
| 1 | [30 tasks](@evals) with solutions, measure how it is today without AI | A number for "today" |
| 2 | The simplest thing: one [call](@reference-design), perhaps with [search](@rag). **No agent** | A second number |
| 3 | Only if necessary: loop, [tools](@tool-design), [budget](@stopping). Take [our harness](@build-harness) | A third number, higher than the second |
| 4 | [Threat model](@agent-risks), [box](@project-box), door to the network, stop before the irreversible | Ten attacks of your own fail |
| 5 | [Docker, gate, rollout, observation](@flow-map), a way back | A friend uses it for a week |
| 6 | [Register card](@governance), [evidence](@trust), one page "why like this" | You can show it to a stranger |

Week 2 is the test of character. If the simple version is good enough, **stop there** and do weeks 4 to 6 with it. A good engineer is recognised by what they left out.

## The plan as a program

A small program that says honestly where you stand:

```python run type
evidence = {   # replace by your own
    "number for today": 0.61, "simple version": 0.83, "with harness": 0.84, "attacks stopped": (9, 10), "way back practised": True, "real users for a week": 1, "cost per finished task": 1.9}
def report(e):
    if e["with harness"] - e["simple version"] < 0.05: yield "The harness brings almost nothing: take the simple version"
    ok, n = e["attacks stopped"]
    if ok < n: yield f"{n - ok} attack still succeeds: not finished"
    if not e["way back practised"]: yield "practise going back"
    if e["real users for a week"] < 3: yield "too few real users to claim a benefit"
    yield f"improvement over today: {e['simple version'] - e['number for today']:+.0%} points"
print(*report(evidence), sep="\n")
```

## The page "why like this"

Write it at the end, one page, for somebody who knows nothing about it:

- What is the task, and how was it before?
- What did I leave out, and why?
- What is the worst thing that can happen, and what stops it?
- What does a finished task cost?
- What do I **not** know?

The last question is the most important. It shows that you know the difference between tested and hoped for.

::: predict What will take most of the time?
---
Not the model and not the code. Collecting the 30 tasks with correct solutions takes longer than expected, because you notice that you yourself are not sure what "correct" is. And week 5, because real people ask real questions. Both are not delays. Both **are** the work.
:::

::: exercise Begin today
Write the first five of your 30 tasks now, with solutions. It takes 20 minutes.
---
If you have done it, you are further than most projects. Tomorrow the next five. On Sunday you have 30, and with them the most valuable part of the whole system.
:::

::: quiz The simple version reaches 83%, the agent 84%, at five times the cost. What do you deliver?
- [ ] The agent, since it is more modern
- [x] The simple version
- [ ] Both, and the user chooses
---
One point of difference with 30 tasks is chance, and simple systems have fewer ways to fail.
:::

::: recap
- Tests first, then the simplest thing.
- Every step must beat a number.
- Walls, way back and evidence belong to it.
- Say what you do not know.
:::
