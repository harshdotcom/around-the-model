---
title: Many answers at once
lead: A bus that waits until everybody has got off wastes most of its seats. The trick that made model servers affordable is to let people get on and off at every stop.
---
## Why together?

From [The speed limit](@speed-limit): bringing the weights is expensive, using them for another conversation is nearly free. So a server works on many answers at the same time. A **batch** is the group that takes one step together.

## The bus that waits

The simple way: collect 8 requests, start, wait until **all** are finished, take the next 8. But one answer has 20 tokens and another one 800. Seven seats drive around empty.

**Continuous batching** decides anew after **every token**: who has finished gets off, who is waiting gets on. The idea comes from the Orca paper of 2022, which measured 36.9 times the throughput of the system it compared with. ([Orca](https://www.usenix.org/conference/osdi22/presentation/yu)) [[documented]]

```sketch w=600 h=230 alt="Left: four seats, all wait for the longest answer. Right: each seat is given to the next request as soon as it is free."
text(10,24,'wait for all',{size:19}); [[60],[190],[40],[90]].forEach(([w],i)=>{box(10,40+i*36,w,28,'',{c:'heap',fill:'heap'}); if(w<190) box(12+w,40+i*36,188-w,28,'empty',{c:'dim',dash:true,size:14})}); line(204,34,204,184,{c:'mut',sw:3}); text(10,212,'next group starts here',{size:17,c:'mut'}); arrow([170,200],[202,188],{c:'mut'});
text(320,24,'get on at every stop',{size:19}); [[60,90,60],[190,40],[40,70,90],[90,120]].forEach((r,i)=>{let x=320; r.forEach((w,k)=>{box(x,40+i*36,w-2,28,'',{c:k%2?'ref':'heap',fill:k%2?'ref':'heap'}); x+=w})}); text(320,212,'hardly an empty seat',{size:17,c:'ok'})
```

## Simulate both

```python run type
import random
from collections import deque
random.seed(7)
lengths = [random.choice([20, 40, 60, 100, 200, 800]) for _ in range(200)]

def wait_for_all(lengths, seats):
    steps = used = 0
    for i in range(0, len(lengths), seats):
        group = lengths[i:i + seats]
        steps += max(group); used += sum(group)
    return steps, used / (steps * seats)

def at_every_stop(lengths, seats):
    waiting, riding, steps, used = deque(lengths), [], 0, 0
    while waiting or riding:
        while waiting and len(riding) < seats:
            riding.append(waiting.popleft())
        riding = [n - 1 for n in riding]
        used += len(riding); steps += 1
        riding = [n for n in riding if n]
    return steps, used / (steps * seats)

for f in [wait_for_all, at_every_stop]:
    steps, full = f(lengths, 16)
    print(f"{f.__name__:<14}{steps:>6} steps, seats used {full:.0%}")
```

Same requests, same seats, several times faster. Nothing about the model was changed.

::: predict If more seats are better, why not 1,000?
---
Each seat needs its KV cache in memory. And with more passengers every step takes a bit longer, so the text comes out more slowly for each one. The number of seats is a decision between "cheap for all" and "fast for each".
:::

## The curve you will measure

Every server has it: with more simultaneous users, the **total** rises, first steeply, then flatter. The speed for **each one** falls. Between them lies your working point: the most users at which the promise "95% get the first token within a second" still holds. ([Load test](@load-test))

::: trap A long text gets on
A new passenger with 100,000 tokens of input needs a long time for the reading. Meanwhile, all others wait for their next token: the text on their screens freezes. Servers therefore cut the reading into pieces and mix them between the writing steps (**chunked prefill**).
:::

::: exercise The cost of one seat
A server costs 4 dollars per hour. With one user, it writes 150 tokens per second. With 64 users, 5,000 together. What does a million tokens cost in both cases?
---
One user: 1,000,000 / 150 = 6,667 s = 1.85 h = **7.40 dollars**. 64 users: 200 s = 0.056 h = **0.22 dollars**. A factor of 33 through nothing but company. Compare this with the price lists in [What a call costs](@price).
:::

::: quiz What is "continuous" about continuous batching?
- [ ] The server never stops
- [x] The group may change after every single token
- [ ] All requests have the same length
---
vLLM, SGLang and the other servers do this by themselves. But you should know it to understand their settings.
:::

::: recap
- Together, answers are far cheaper than alone.
- Changing the group at every token keeps the seats full.
- More seats: more in total, less for each one.
- Your promise about speed decides how many seats you use.
:::
