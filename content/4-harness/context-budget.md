---
title: The context is a budget
lead: A million tokens fit on the desk. That does not mean that anyone can work well at such a desk.
---
## Fuller means worse

You know the [context window](@context-window) from part 1. For an agent, it fills up by itself: every tool result stays there. After 40 steps, 90% of it is old rubbish.

A company called Chroma tested 18 models in 2025: **all** became less reliable as the text grew longer, even far below the limit. A focused prompt of about 300 tokens beat a full one of 113,000 that contained the same answer. ([Context rot](https://trychroma.com/research/context-rot)) [[reported]] Newer models are better at this. But the direction remains.

Anthropic's rule: look for the **smallest set of tokens with the strongest signal** that leads to the goal. ([Context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)) [[documented]]

```sketch w=600 h=200 alt="Two desks. Left: rules, task and a mountain of old results. Right: rules, task, a small note and only the current file."
text(20,24,'grows by itself',{size:19,c:'mut'}); box(20,36,250,26,'rules, tools',{c:'ref',fill:'ref',tc:'ink',size:15}); box(20,64,250,90,'old search results, old files,\nerrors of an hour ago ...',{c:'mut',fill:'mut',tc:'ink',size:16}); box(20,156,250,26,'the task, somewhere',{c:'heap',fill:'heap',tc:'ink',size:15}); text(330,24,'tidied up',{size:19,c:'ok'}); box(330,36,250,26,'rules, tools',{c:'ref',fill:'ref',tc:'ink',size:15}); box(330,64,250,26,'note: what is done, what is next',{c:'own',fill:'own',tc:'ink',size:15}); box(330,92,250,34,'only the current file',{c:'ok',fill:'ok',tc:'ink',size:15}); box(330,128,250,26,'the task, at the end',{c:'heap',fill:'heap',tc:'ink',size:15}); text(330,178,'room to think',{size:17,c:'soft'})
```

## Make a budget

Give each part a fixed upper limit, like in a household. Then the question is no longer "does it still fit?" but "**who has overspent?**"

```python run type
budget = {"rules": 3_000, "tool cards": 6_000, "memory": 2_000, "results": 25_000, "history": 12_000, "task": 2_000}
now = {"rules": 2_100, "tool cards": 18_500, "memory": 900, "results": 61_000, "history": 7_000, "task": 400}

total = sum(now.values())
print(f"{'':<12}{'now':>8}{'limit':>8}   share")
for part, limit in budget.items():
    bar = "#" * round(now[part] / total * 40)
    print(f"{part:<12}{now[part]:>8,}{limit:>8,}   {bar} {'<- over' if now[part] > limit else ''}")
print(f"{'together':<12}{total:>8,}{sum(budget.values()):>8,}")
```

Such a table, printed for every step, is the first thing to build in a harness. Most people are astonished at the line "tool cards".

## Four ways to keep it small

| Way | Idea | Lesson |
|---|---|---|
| **Do not let it in** | Shorten results before they arrive | [Tool results](@tool-results) |
| **Fetch when needed** | Only a file name now, the content later | [Skills](@skills), [Notes](@notes) |
| **Throw it out** | Old results replaced by a line, or everything summarised | [Compaction](@compaction) |
| **Read elsewhere** | A helper reads 50 pages and brings half a page | [Subagents](@subagents) |

The first is the best. What never arrives costs nothing and distracts nobody.

::: hand What does a careless result cost?
A tool returns 12,000 tokens in step 3 of 40, of which 200 were needed. It stays until the end. How many tokens are read superfluously? At 0.20 dollars per million from the cache, and at 4 dollars without?
---
11,800 × 37 = **436,600 tokens**. With cache **0.09 dollars**, without **1.75 dollars**. For one single careless result, in one single run.
:::

::: predict Somebody puts the whole handbook (80,000 tokens) into every prompt "because there is a million". What speaks against it, apart from the money?
---
The waiting time at the start. The answer gets less reliable, because similar paragraphs distract from the right one. And nobody maintains it: contradictions in the handbook become contradictions in the behaviour. Better: a table of contents of one page and a tool that opens the chapter.
:::

::: exercise Sort it
What goes into every call, what is fetched when needed, what stays outside? (a) today's date, (b) the 60 rules for returns, (c) the task, (d) the last 30 tool results, (e) the price list with 5,000 items, (f) "never send money".
---
Every call: (c), (f), and (a) at the **end**, not at the beginning, because of the cache. When needed: (b) the paragraph that fits, (e) through a tool. Outside: (d) in the log, in the context only the last three or four in full.
:::

::: quiz What do you build first?
- [x] A display of how many tokens each part takes up in each step
- [ ] Automatic summaries
- [ ] A larger context window
---
Without the display, you shorten in the wrong place.
:::

::: recap
- More text makes models less reliable, long before the limit.
- A budget per part, and a display for each step.
- Not letting it in is better than throwing it out.
- The smallest set with the strongest signal.
:::
