---
title: How to read a forecast
lead: "In 2027, everyone will explain the future to you. Learn to separate three things: what happened, what somebody measured, and what somebody wishes."
---
## Three kinds of sentence

```sketch w=600 h=170 alt="Three boxes: happened, can be checked. Measured, depends on the question. Forecast, depends on who is speaking."
[['it happened','a law, a price list,\na release','ok'],['it was measured','ask: which question,\nwhich people, who paid?','own'],['it is forecast','ask: how often was\nthis source right?','mut']].forEach(([a,b,c],i)=>{box(10+i*198,16,184,54,a,{c,fill:c,tc:'ink',size:19}); text(102+i*198,104,b,{size:16,c:'soft',anchor:'middle'})})
```

In this part, every forecast carries the label [[forecast]]. That is not politeness. Without the label, in half a year nobody knows any more whether it was a fact.

## The same question, four answers

"How many companies use agents?" In the second half of 2026 there were these answers:

| Survey | Question asked | Answer |
|---|---|---|
| [Gartner, CIO survey](https://www.stanventures.com/news/ai-agent-adoption-doubled-in-a-year-says-gartner-report-7843/) | Have you deployed agents? | 37% [[reported]] |
| [McKinsey](https://www.mckinsey.com/~/media/mckinsey/business%20functions/quantumblack/our%20insights/the%20state%20of%20ai/the-state-of-ai-in-2026-on-the-road-to-roi-aug-2026.pdf) | Are you **scaling** them in at least one area? Companies above 1 billion dollars | 40% |
| The same | The same, smaller companies | 22% |
| [Gartner, December](https://www.gartner.com/en/newsroom/press-releases/2026-12-08-gartner-says-35-percent-of-organizations-remain-locked-in-the-ai-pilot-phase) | Are you still in the trial phase? | 35% |

None of them is wrong. They ask **different things**. Whoever quotes only the number, without the question, is telling you nothing.

## Extending a line

The favourite method: take a curve and draw it further. How dangerous this is, you can calculate yourself.

```python run type
start, today = 27.0, "November 2026"          # hours, the best measured value in METR's report
def after(months, doubling): return start * 2 ** (months / doubling)

print("months   if doubling takes 2.1 / 3.6 / 4.9 months     if it slows down")
for m in (0, 6, 12, 18):
    fast, mid, slow = (after(m, d) for d in (2.1, 3.6, 4.9))
    flat = start * (1 + 3 * (1 - 2 ** (-m / 4)))
    print(f"{m:>4}   {fast:>10,.0f} {mid:>8,.0f} {slow:>8,.0f} hours {flat:>18,.0f} hours")
```

2.1 and 4.9 are the ends of the range that METR itself gives for its doubling time. After 18 months, the two ends are **a factor of 30** apart. And the last column, a curve that flattens out, cannot be ruled out from today's points alone. An honest forecast is therefore a range, and it becomes wider each month.

## Four questions for each forecast

1. **Who says it, and what do they sell?** A seller of agents forecasts many agents.
2. **What exactly, by when?** "AI will change everything" cannot be wrong, so it says nothing.
3. **Was the source right before?** Look for its forecasts from three years ago.
4. **What do I do differently if it is true?** If nothing: read on.

The fourth is the most important. You do not need to know the future. You need decisions that are all right in **several** futures.

```python run type
futures = ["fast progress", "as so far", "disappointment"]
plans = {"build everything around one agent product": [9, 5, 1], "good tests, thin layer, own data": [7, 7, 6], "wait": [2, 3, 5]}
best = [max(p[i] for p in plans.values()) for i in range(3)]
for name, value in plans.items():
    regret = [b - v for b, v in zip(best, value)]
    print(f"{name:<42} benefit {value}  greatest regret {max(regret)}")
```

The points are invented; the way of thinking is old and good: choose the plan with the smallest **greatest regret**. (This is called minimax regret.)

::: predict A forecast by a big analyst firm: "Over 40% of agent projects will be cancelled by the end of 2027." It is from June 2025. What do you do with it?
---
It is a clear statement with a date, so it can be checked. ([Gartner](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027)) [[forecast]] But: nobody will be able to count it exactly. The useful part is the **reason** it gives: cost, unclear benefit, weak control of risks. You can check these three for your own project today, whether or not the 40% comes true.
:::

::: exercise Your own forecast diary
Write down three forecasts on AI for June 2027, each with a probability. For example: "An open model passes my 50 tasks as well as the best rented one: 60%."
---
On 30 June, look. Of the things to which you gave 60%, about 6 of 10 should come true. If it is 10 of 10, you were too cautious; if 3, too sure. Few people do this. It is the quickest way to become modest and better.
:::

::: quiz Two surveys give 37% and 22%. What do you look at first?
- [ ] Which one is newer
- [ ] Which company is better known
- [x] What exactly was asked, and whom
---
"Deployed" and "scaling" are different things, and small and large companies too.
:::

::: recap
- Happened, measured, forecast: label them.
- Always quote the question with the number.
- A range that grows is more honest than a line.
- Choose plans that are bearable in several futures.
:::
