---
title: Fast on average is not fast
lead: "The answer takes two seconds" says almost nothing. Which seconds, for whom, and how bad on a bad day?
---
## Three waiting times

```sketch w=600 h=190 alt="A time line with three spans: time to first token, time between tokens, and the total."
arrow([20,130],[580,130],{c:'soft'}); person(34,128,'asks',{size:16}); for(let i=0;i<9;i++) dot(230+i*36,130,'heap',13); line(48,66,226,66,{c:'own',sw:3}); text(60,56,'time to first token',{size:18,c:'own'}); line(302,104,338,104,{c:'heap',sw:3}); text(268,94,'between tokens',{size:17,c:'heap'}); line(48,26,518,26,{c:'ref',sw:3}); text(240,18,'total time',{size:18,c:'ref'}); text(524,154,'done',{size:16,c:'soft'})
```

- **Time to first token** (TTFT): the silence before anything happens. People feel this one most.
- **Time between tokens** (also "time per output token", TPOT): how fast the text flows. Beyond about 10 tokens per second it is faster than most people read.
- **Total time**: what another program waits for, because it usually needs the complete answer.

::: hand Put them together
First token after 0.6 s, then 25 milliseconds per token, 400 tokens. When is the answer complete?
---
0.6 + 399 × 0.025 = 0.6 + 9.98 ≈ **10.6 seconds**. For a chat window that is fine. As one of eight steps in a chain it is not.
:::

## The average hides the bad days

```python run type
import random
random.seed(4)

def request():
    t = random.gauss(1.2, 0.2)
    if random.random() < 0.04:              # now and then: a long queue, a retry, a cold server
        t += random.uniform(6, 15)
    return max(0.3, t)

times = sorted(request() for _ in range(10_000))
def percentile(p):
    return times[int(len(times) * p / 100) - 1]

print(f"average {sum(times) / len(times):.1f} s")
for p in [50, 95, 99]:
    print(f"p{p}     {percentile(p):.1f} s")
```

**p95** means: 95 of 100 requests were at least this fast. The other five were slower. The average of this service looks harmless. But one user in a hundred waits many times longer, and a person who sends 50 messages a week meets that wait every other week.

## Chains collect bad luck

An agent makes many calls, one after the other. If each call is slow with a chance of 4%, how likely is at least one slow call?

```python run
for calls in [1, 5, 20, 50]:
    print(f"{calls:>3} calls in a row: {1 - 0.96 ** calls:.0%} have at least one slow call")
```

::: idea Say it as a promise
A good speed target has four parts: which time, for how many of the requests, how long, and under what load. For example: "Time to first token under 1 second for 95% of requests, with up to 40 users at once."
:::

This is called a **service level objective** (SLO). It decides how much hardware you need. In [Capacity](@capacity) you will compute it.

::: predict Which user would rather have 5 tokens per second starting at once than 100 tokens per second starting after 6 seconds?
---
Somebody who reads along in a chat, and even more somebody on the phone with a [voice assistant](@case-voice), where silence feels like a broken line. A program that waits for the complete answer prefers the second.
:::

::: exercise Read a report
"Average latency improved from 2.4 to 2.1 seconds. p99 went from 9 to 21 seconds." Would you ship this change?
---
Usually not. Most people will not notice 0.3 seconds. One in a hundred now waits 21 seconds and thinks the product is broken. First find out what happens to those: often it is a retry that starts too late, or a queue.
:::

::: quiz What does "p95 = 3 seconds" mean?
- [ ] The average of the slowest 5% is 3 seconds
- [x] 95% of the requests took 3 seconds or less
- [ ] 95% of the requests took exactly 3 seconds
---
And it says nothing about how slow the other 5% were. That is what p99 is for.
:::

::: recap
- Separate the first token, the time between tokens, and the total.
- Use p50, p95 and p99. The average hides the worst.
- Long chains of calls meet the slow cases nearly always.
- Write the target as a promise with a load attached.
:::
