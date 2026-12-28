---
title: Throwing things away
lead: Every part of the harness is a bet that the model cannot do something by itself. Models get better. So your bets expire.
---
## Crutches

In spring, your agent forgot the goal after 20 steps. You built a reminder. In autumn, a new model does not forget it any more. The reminder stays, costs tokens, and sometimes confuses it: "Next: run tests", although they have long been run.

Anthropic puts it like this: every part contains an **assumption about what the model cannot do**, and these assumptions have to be tested again with each new model. In their own system, whole parts were dropped within two generations. ([Harness design](https://www.anthropic.com/engineering/harness-design-long-running-apps), March 2026) [[reported]]

```sketch w=600 h=200 alt="Over three model generations, the crutches become fewer, while walls, checks and logs stay."
[['spring',60],['summer',240],['autumn',420]].forEach(([t,x],i)=>{text(x+60,24,t,{size:18,anchor:'middle'}); for(let k=0;k<3-i;k++) box(x,36+k*28,120,24,['reminder','small stages','forced restart'][k],{c:'mut',fill:'mut',tc:'ink',size:15}); box(x,128,120,26,'checks, log',{c:'ok',fill:'ok',tc:'ink',size:14.5})}); text(16,186,'crutches go',{size:17,c:'mut'}); text(140,186,'walls stay',{size:17,c:'ok'})
```

## What goes, what stays?

| Crutch: for a weakness of the model | Wall: for the world |
|---|---|
| Reminders, step-by-step prescriptions | Permissions, sandbox |
| Many examples for simple things | Budgets and limits |
| Forced division into small steps | Tests and checks |
| Repairing broken JSON | Log and undo |
| "Think carefully about..." | Facts about your company |

Walls stay even with a perfect model. You also give a brilliant new colleague no key to the safe on the first day.

## Leave one out

```python run type
import random

PARTS = {"goal reminder": 0.00, "forced restart": -0.03, "check before done": 0.14, "examples": 0.01, "error texts with a hint": 0.06, "plan file": 0.05}
TOKENS = {"goal reminder": 900, "forced restart": 5000, "check before done": 2500, "examples": 6000, "error texts with a hint": 200, "plan file": 1200}

def measure(parts, tasks=4000, seed=5):
    rng = random.Random(seed); p = 0.62 + sum(PARTS[x] for x in parts)         # invented effects: in reality you do not know them
    return sum(rng.random() < p for _ in range(tasks)) / tasks

everything = measure(PARTS)
print(f"with everything: {everything:.1%}")
for part in PARTS:
    without = measure([x for x in PARTS if x != part])
    change = without - everything
    verdict = "KEEP" if change < -0.02 else "remove"
    print(f"without {part:<24}{change:+.1%}   saves {TOKENS[part]:>5} tokens per run   {verdict}")
```

This way of testing is called **ablation**. The numbers are invented; what matters is the method: leave out **one** part, measure, put it back, next one. At the end, remove all the superfluous ones **together** and test once more, because parts can stand in for each other.

::: predict Two parts individually show no effect. You remove both, and quality falls by 10 points. Why?
---
Each did the work of the other. For example the reminder and the plan file: both keep the goal present. Without one, the other is enough. That is why the final test with everything removed is needed.
:::

## A calendar entry

- **With each new model**: test "everything" against "as little as possible". Start with the bare one: model, tools, walls. Add back only what a test demands.
- **Each quarter**: read the system prompt aloud. For every sentence: "Which failure does it prevent, and did we see it this year?"
- **For every new part**: write beside it which mistake it is for and with which model it was seen. Otherwise nobody will dare to delete it later.

::: exercise Clean this prompt
"You are a world-class expert. Think step by step. ALWAYS answer in valid JSON!!! Do not forget to use the tools. Refunds above 500 rupees need a yes from the team lead. Never invent an order number. Be friendly but professional. Our week begins on Monday."
---
Gone: "world-class expert", "step by step", "do not forget the tools" (old crutches). JSON is enforced by the [schema](@structured-output). The 500 rule goes into the gate, one short sentence can stay so that the model knows about it. "Never invent" is taken over by a check against the database. "Friendly" better as an example. "Our week begins on Monday" stays: it is a **fact** that no model can know.
:::

::: quiz Which part do you remove **not** even if the new model never makes this mistake in the test?
- [ ] The reminder of the goal
- [x] The limit for payments
- [ ] The examples for the date format
---
Walls protect against the rare and the malicious. A test of 200 tasks does not show either.
:::

::: recap
- Each part is a bet on a weakness. Bets expire.
- Crutches go, walls stay.
- Leave out one at a time, then all superfluous ones together.
- Write beside each part why it is there.
:::
