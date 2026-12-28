---
title: "Pattern: first the plan"
lead: Let the model write the whole plan before it does anything. Then you can read it, check it, run parts at the same time, and change it when reality objects.
---
## Why not simply start?

The [single loop](@agent-loop) decides only the **next** step. That is flexible. But it can lose its way like a walker who looks only at the ground. With a plan:

- A person or your code can **check it beforehand**. "Step 4 deletes the old table. Is that right?"
- Steps without dependence run **at the same time**.
- The expensive model plans once, a cheaper one carries it out.

```sketch w=600 h=190 alt="A plan as a net: weather, flights and calendar can be done at once, the hotel needs the flight, the booking needs everything and a yes."
[['calendar',14,20],['flights',14,76],['weather',14,132]].forEach(([t,x,y])=>box(x,y,110,42,t,{c:'ref',fill:'ref',tc:'ink',size:17})); box(200,76,110,42,'hotel',{c:'ref',fill:'ref',tc:'ink',size:17}); box(370,76,90,42,'offer',{c:'heap',fill:'heap',tc:'ink',size:17}); box(520,76,70,42,'book',{c:'mut',fill:'mut',tc:'ink',size:17}); arrow([128,97],[196,97]); arrow([128,41],[366,86],{bend:-.1}); arrow([128,153],[366,110],{bend:.1}); arrow([314,97],[366,97]); arrow([464,97],[516,97]); text(478,66,'yes?',{size:18,c:'own'})
```

## A plan is data

Do not let it be written as text, but as a list with fields. Then your code can check it before anything happens.

```python run type toy
KNOWN = {"calendar": "read", "flights": "read", "weather": "read", "hotels": "read", "offer": "read", "book": "change"}

plan = [   # this would come from the model, as structured output
    {"id": 1, "tool": "calendar", "needs": []},
    {"id": 2, "tool": "flights", "needs": [1]},
    {"id": 3, "tool": "weather", "needs": []},
    {"id": 4, "tool": "hotels", "needs": [2]},
    {"id": 5, "tool": "offer", "needs": [3, 4]},
    {"id": 6, "tool": "book", "needs": [5]},
]

def check(plan):
    ids, errors = {s["id"] for s in plan}, []
    for s in plan:
        if s["tool"] not in KNOWN: errors.append(f"step {s['id']}: unknown tool {s['tool']}")
        if not set(s["needs"]) <= ids: errors.append(f"step {s['id']} needs a step that does not exist")
    return errors

def waves(plan):
    """Which steps can run at the same time?"""
    done, rest = set(), list(plan)
    while rest:
        now = [s for s in rest if set(s["needs"]) <= done]
        if not now: raise ValueError("the plan goes round in a circle")
        yield now
        done |= {s["id"] for s in now}
        rest = [s for s in rest if s["id"] not in done]

print("errors:", check(plan))
for n, wave in enumerate(waves(plan), 1):
    ask = "  <- ask first!" if any(KNOWN[s["tool"]] == "change" for s in wave) else ""
    print(f"wave {n}: {[s['tool'] for s in wave]}{ask}")
plan[0]["needs"] = [6]
try: list(waves(plan))
except ValueError as e: print("refused:", e)
```

## The plan is wrong. And then?

It always is, a little. Step 2 finds: no flights on that day. There are three ways to react:

1. **Carry on regardless.** The worst. Books a hotel in a city you cannot reach.
2. **Make a new plan** from what is now known. The usual answer: after each wave, ask the planner: "Is the rest still right?"
3. **Stop and ask** if the goal itself is touched.

::: predict Someone says: "Then we re-plan after each step, to be safe." What is that?
---
The [single loop](@agent-loop) again, only more expensive. Re-plan when something **unexpected** has happened: an error, an empty result, a number outside the expected range. Your code can recognise this.
:::

## A plan is also protection

If the plan was made from **your** request, before a foreign text was read, then a web page cannot bring in new steps later. "Read page, summarise" does not contain "send mail". This idea is used in secure designs. ([Prompt injection](@injection)) [[documented]]

::: exercise Plan it
"Move our newsletter to a new provider." Write 7 steps with needs, and mark the ones that need a yes.
---
1 export the subscribers (reads). 2 create an account at the new provider (yes). 3 rebuild the templates, needs 2. 4 import a test group of 20, needs 1, 2. 5 send a test, needs 3, 4 (yes). 6 import everyone, needs 5 (yes). 7 switch off the old one after 30 days, needs 6 (yes). Four yeses, all before steps that cannot simply be taken back.
:::

::: quiz When is a plan better than the single loop?
- [ ] Always, since planning is good
- [x] When parts are independent, or when somebody should check before anything happens
- [ ] When the task is completely unknown
---
When you know nothing yet, the plan is a guess. Then first explore with a small loop, then plan.
:::

::: recap
- The plan as data: steps, tools, needs.
- Check it before the first step: tools, order, dangerous steps.
- Run independent steps in waves.
- Re-plan when something unexpected happens, not all the time.
:::
