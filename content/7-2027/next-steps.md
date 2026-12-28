---
title: What now?
lead: You have come a long way. Here is what stays when the model names of 2026 have been forgotten, and where to go next.
---
## Ten sentences that remain

1. A model writes the next token. **Everything else is around it**, and you build that.
2. Take the simplest thing that passes the test.
3. No test, no progress, only opinions.
4. Errors multiply along the chain. Check in between.
5. The context is expensive and limited. Put in what matters.
6. What an agent reads is data, never an order.
7. The wall is code, not a request. And no wall without a network rule.
8. Every deployment needs a way back that has been practised.
9. Count the cost per finished task, not per token.
10. Only depend on something if you know what you will do without it.

```sketch w=600 h=250 alt="The model in the middle, around it rings: harness, sandbox, operation, people and law."
[[570,232,'soft','people and law'],[450,180,'ok','operation'],[330,128,'mut','sandbox'],[214,78,'ref','harness']].forEach(([w,h,c,t])=>{shape('ellipse',[300,125,w,h],{c}); text(300,125-h/2+20,t,{size:15.5,c,anchor:'middle'})}); text(300,142,'model',{size:20,c:'heap',anchor:'middle'})
```

## Staying up to date without drowning

Every day there are a hundred announcements. A calm rhythm:

- **Each month**, one hour: the [numbers sheet](@numbers) of this course. Which entries are no longer right? Look at the linked sources and correct them.
- **Each quarter**, half a day: run your tests with two new models. Keep or change.
- **Each half-year**: look at your [forecasts](@forecasts). What was wrong?
- **Every day**: nothing. What is really important will still be important in three weeks.

A good filter for any news:

```python run type
def worth_reading(primary_source, can_try_it, changes_my_decision, only_a_ranking=False):
    if changes_my_decision and primary_source: return "read today"
    if can_try_it: return "try with my 30 tasks, this quarter"
    if only_a_ranking: return "skip"
    return "wait three weeks"
print("provider switches off my model:", worth_reading(True, False, True))
print("new open model released:", worth_reading(True, True, False))
print("'model X beats everybody':", worth_reading(False, False, False, True))
```

## Where to go next

- **Deeper into safety**: [The Defender's Notebook](https://harshdotcom.github.io/defenders-notebook/), above all the chapters on cryptography and AI security.
- **Deeper into the machine**: [Rust from First Principles](https://harshdotcom.github.io/learn-rust/). Sandboxes, model servers and robots are more and more often written in it.
- **Into the physical world**: robots, simulation, control. The lessons on [agents with a body](@physical-ai) and the [robot in 60 lines](@robot-agents) are the bridge.

## How to keep it

You forget half within a week if you do not use it. Three things help, and all three are in this course:

1. The [review questions](@review), mixed, ten a day.
2. **Explain one lesson to somebody** who does not know it. Where you get stuck, read it again.
3. Build. The [final project](@capstone) is worth more than reading everything twice.

::: predict If you could keep only one habit from this course, which would it be?
---
My suggestion: before you build something, write down **how you will notice that it works**. Almost everything follows from this: tests, limits, costs, the honest "I do not know". It worked before AI, and it will still work when nobody says "AI" any more because it is everywhere.
:::

::: exercise A letter to yourself
Write three sentences: What do I build in the next six weeks? For whom? How do I notice that it works? Put a date on it.
---
Hang it where you see it. On the date, read it aloud. And now close this page and begin.
:::

::: recap
- The names change, the ten sentences stay.
- Look monthly, test quarterly, ignore daily.
- Security, Rust, robots: three ways onwards.
- Begin small. Begin today.
:::
