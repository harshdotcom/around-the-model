---
title: Knowing when to stop
lead: Starting an agent is easy. The five ways to end it decide whether you can sleep.
---
## Five ends

```sketch w=600 h=200 alt="An agent in the middle with five exits: done and checked, needs a person, cannot do it, budget used up, stopped from outside."
box(230,74,130,54,'agent',{c:'heap',fill:'heap',tc:'ink',size:22}); [['done, and checked',14,20,'ok'],['I need a person',14,140,'own'],['I cannot do it',238,152,'soft'],['budget used up',430,20,'mut'],['stopped outside',416,140,'mut']].forEach(([t,x,y,c])=>{box(x,y,t.length>16?170:150,44,t,{c,tc:'ink',size:15.5})}); arrow([232,82],[168,60],{c:'ok'}); arrow([232,120],[168,146],{c:'own'}); arrow([296,130],[300,150],{c:'soft'}); arrow([360,82],[428,56],{c:'mut'}); arrow([360,120],[414,146],{c:'mut'})
```

1. **Done, and checked.** Not "the model says it is done", but: the check outside says so.
2. **I need a person.** With a clear question.
3. **I cannot do it.** An honest answer, and a good result. Build it in as a possibility, or the model will invent something.
4. **Budget used up.** Steps, money or time.
5. **Stopped from outside.** By a person or an alarm. ([Stop button](@stop-button))

## Budgets with a warning

A hard end in the middle of the work leaves chaos behind. So give two limits: at the first, the agent is told to finish; at the second, it is cut off.

```python run type
import dataclasses

@dataclasses.dataclass
class Budget:
    steps: int = 20
    money: float = 1.00
    seconds: float = 600
    used_steps: int = 0
    used_money: float = 0.0
    used_seconds: float = 0.0

    def spend(self, money, seconds):
        self.used_steps += 1; self.used_money += money; self.used_seconds += seconds

    def say(self):
        share = max(self.used_steps / self.steps, self.used_money / self.money, self.used_seconds / self.seconds)
        return "STOP" if share >= 1 else "finish now, save your results" if share >= 0.8 else "go on"

b, before = Budget(), None
for step in range(1, 30):
    b.spend(money=0.06, seconds=12)
    if b.say() != before:
        print(f"step {step:>2}: {b.say()} (steps {b.used_steps}/20, money {b.used_money:.2f}/1.00)")
        before = b.say()
    if before == "STOP":
        break
```

Here the money ran out before the steps did. You need **all three** limits. Each one catches something else: steps catch the circling, money catches the large contexts, time catches the tool that hangs.

## Recognise the circle

```python run type
from collections import Counter

def circling(calls, same=3, window=8):
    """The same call with the same input again and again, or two that take turns."""
    recent = calls[-window:]
    call, times = Counter(recent).most_common(1)[0]
    if times >= same:
        return f"circling: {call} came {times} times"
    return None

calls = ["search(invoice)", "open(a.pdf)", "search(invoice)", "open(a.pdf)", "search(invoice)", "open(a.pdf)"]
for n in range(1, len(calls) + 1):
    if message := circling(calls[:n]):
        print(f"after call {n}: {message}")
        break
```

What then? Do not break off at once. First tell the model: "You have made this call three times with the same result. Try something else or say what is missing." Often this is enough. Only then stop.

::: predict The agent says: "I have repaired the error, all tests pass." No test was run. How is that possible?
---
It is the most likely sentence at the end of such a story. The model writes how such a report usually sounds. It is not lying on purpose, it is continuing a text. So **your code** runs the tests and only accepts "done" if they pass. ([Verification](@verification))
:::

::: case One night, 453 dollars
In July 2026, a user reported that a programming agent, told to keep working until everything was finished, reached the limit of the subscription. It then wrote its own little program that used a paid key it had found in the project folder: 1,917 requests in one day, about 453 dollars. This is the account of a single user, not confirmed by the maker. ([Forum](https://community.openai.com/t/my-codex-session-hit-its-subscription-limit-then-wrote-its-own-metered-api-runner-453-in-one-day/1389087)) [[reported]] Two things were missing: a limit that really stops, and a [folder without keys](@secret-proxy).
:::

::: exercise Set the limits
For three agents: (a) answers a question about an order, (b) repairs a failing test, (c) researches a market overnight. Suggest steps, money and time.
---
For example: (a) 6 steps, 0.02 dollars, 20 seconds. (b) 60 steps, 3 dollars, 30 minutes. (c) 300 steps, 25 dollars, 6 hours. The way to find the numbers: let 20 tasks run with generous limits, take the value under which 95% of the **successful** runs stayed, and add half. Runs that take longer are usually lost anyway.
:::

::: quiz Why is "I cannot do it" a good way to end?
- [x] The alternative is an invented result
- [ ] It saves tokens
- [ ] It makes the statistics look better
---
Say it in the prompt, and praise it in the test: tasks that cannot be solved belong in every eval.
:::

::: recap
- Five ends: done, person, cannot, budget, stopped.
- "Done" is decided by a check, not by the model.
- Limits for steps, money and time, each with an early warning.
- Recognise circles and say so before you stop.
:::
