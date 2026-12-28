---
title: Everything fails, so plan the failure
lead: Model servers are busy, networks break, answers get cut off. Four small tools turn most of these into something the user never notices.
---
## Tool one: a time limit

A call without a limit can hang for ever, and everything behind it hangs too. Set a limit for the **first token** (for example 10 seconds) and one for the **whole** answer.

## Tool two: try again, but politely

Many errors are gone a second later. So wait and repeat. If all your servers wait exactly one second and then all come back together, you hit the sick server again, all at once. So wait longer each time, and add some **chance**.

```python run type
import random
random.seed(2)

def waits(tries, base=1.0, cap=30.0):
    return [random.uniform(0, min(cap, base * 2 ** n)) for n in range(tries)]

for client in range(3):
    print("client", client, [f"{w:.1f}" for w in waits(5)])
```

This is **exponential backoff with jitter**. Try again only where it can help:

| Answer | Try again? |
|---|---|
| "Too many requests" (429), "overloaded", connection broken | Yes, politely. If the server names a waiting time, obey it |
| "Too long", "wrong field" (400) | No. The same request will fail again |
| "Not allowed" (401, 403) | No. Tell a person |
| A complete but wrong answer | That is not a failure of the network. See [structured output](@structured-output) |

::: predict Your program tries 3 times. It calls a service that itself tries 3 times, which calls the model through a library that tries 3 times. The model is overloaded. How many calls does one click cause?
---
3 × 3 × 3 = **27**. The overloaded server gets 27 times the load at the worst moment. Repeat at **one** place only, and give the whole chain a common time limit.
:::

## Tool three: a fuse

If a server has failed ten times in a row, the eleventh try is a waste. A **circuit breaker** stops asking for a while and then tries carefully once.

```python run type
class Fuse:
    def __init__(self, limit=3, rest=10):
        self.limit, self.rest, self.failures, self.open_until = limit, rest, 0, 0

    def call(self, now, action):
        if now < self.open_until:
            return "skipped, using plan B"
        try:
            result = action()
            self.failures = 0
            return result
        except ConnectionError:
            self.failures += 1
            if self.failures >= self.limit:
                self.open_until = now + self.rest
            return "failed"

def server(now):
    if now < 12:
        raise ConnectionError
    return "answer"

fuse = Fuse()
for now in [0, 1, 2, 3, 8, 11, 12, 13]:
    print(f"second {now:>2}: {fuse.call(now, lambda: server(now))}")
```

## Tool four: a plan B

What do you do when the model is really not available?

```sketch w=600 h=150 alt="A staircase going down: large model, second vendor, small own model, saved answer, honest message."
[['main model','heap'],['second model','heap'],['stored answer','own'],['honest words','ref']].forEach(([t,c],i)=>box(10+i*146,14+i*26,136,42,t,{c,fill:c,tc:'ink',size:17})); text(10,136,'worse with each step, but never silence',{size:17,c:'soft'})
```

A second vendor sounds easy. But the prompt was tuned for the first, and the second behaves differently. A plan B that was never tested is a hope. Run your [eval](@evals) with it, and once a month send a small part of the real traffic there.

::: trap Half an answer
If the token limit is reached, the answer simply stops in the middle, and the server still says "success". The only sign is the **reason for stopping** in the reply (often `length` or `max_tokens` instead of `stop`). Check it every time.
:::

::: exercise A payment
Your assistant orders a book by calling a shop's server. The connection breaks after sending. Should you try again?
---
You do not know whether the order arrived. Trying again may buy two books. The solution is a number that you invent **before** the first try and send with each: "this is order attempt 8f21". The shop recognises the repetition and does it only once. This is called **idempotency**, and for agents it is so important that it returns in [Durable work](@durable).
:::

::: quiz Why add chance to the waiting time?
- [ ] So that attackers cannot predict it
- [x] So that many clients do not all come back at the same moment
- [ ] It makes the average wait shorter
---
A server that is just recovering dies again if everybody comes back at once.
:::

::: recap
- Limits for time, for the first token and for the whole.
- Repeat politely, with growing and random waits, at one place only.
- A fuse protects both sides. Plan B must be tested.
- Check why the answer ended.
:::
