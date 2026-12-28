---
title: Why 90% busy means a long wait
lead: A model server can work on a certain number of answers at once. What happens when more people come follows from two short laws.
---
## Law one: how many are inside

If 4 people per second enter a shop and each stays 3 seconds, how many are inside on average? 4 × 3 = 12. This is **Little's law**. It holds for shops, motorways and model servers:

**inside = arrivals per second × seconds each one stays**

::: hand Your chat
20,000 questions a day. Half of them come within three hours in the evening. An answer takes 6 seconds. How many are being written at the same time in the evening?
---
10,000 questions / 10,800 seconds = 0.93 per second. × 6 seconds = **5.6 at the same time**. Fewer than most people expect. Do this sum before you buy anything.
:::

## Law two: the last places cost the most

People do not come evenly. Sometimes three come at once, then nobody for a while. As long as many places are free, it does not matter. When nearly all are taken, every small crowd creates a queue that hardly gets shorter.

```python run type
def average_wait(per_second, work, places):
    """Erlang's formula: people arrive at random, and work takes random time."""
    load = per_second * work
    busy = load / places
    if busy >= 1:
        return busy, float("inf")
    b = 1.0
    for k in range(1, places + 1):
        b = load * b / (k + load * b)
    must_wait = b / (1 - busy * (1 - b))
    return busy, must_wait * work / (places - load)

for per_second in [2.0, 3.0, 4.0, 4.8, 5.2, 5.4]:
    busy, wait = average_wait(per_second, work=3.0, places=16)
    print(f"{per_second} per second: {busy:4.0%} busy, average wait {wait:5.2f} s")
```

```sketch w=600 h=200 alt="A curve that is flat for a long time and then rises steeply close to 100 percent busy."
arrow([50,170],[560,170],{c:'soft'}); arrow([50,170],[50,16],{c:'soft'}); shape('path',['M50 166 C250 165 380 160 440 136 S510 60 520 20'],{c:'mut',sw:3}); text(60,30,'wait',{size:18,c:'soft'}); text(480,194,'100% busy',{size:17,anchor:'middle',c:'mut'}); text(250,194,'50%',{size:17,anchor:'middle',c:'soft'}); line(420,170,420,148,{c:'ok',sw:3}); text(330,120,'plan for here',{size:18,c:'ok'})
```

From 75% to 98% busy, the wait does not grow by a third. It explodes.

::: predict Your server is 60% busy and everything is fine. Marketing expects 60% more visitors tomorrow. What do you say?
---
60% × 1.6 = 96%. The wait will be terrible, although "there is still 4% free". You need more places, shorter answers, or a plan for who waits.
:::

## What to do with a queue

- **Give it an end.** A queue of 500 people means that the last one gets the answer when they are long gone. Better an honest "please try again in a minute" at once.
- **Different queues** for people and for machines. A person in front of the screen goes before the nightly report.
- **Move work that can wait** into the night or into the half-price batch mode.
- **Drop what is outdated.** If the user has closed the window, take their request out.

```python run type
import heapq
queue = []
for order, (who, urgent, waiting_until) in enumerate([("nightly report", 5, 999), ("Asha", 1, 40), ("Ravi", 1, 12), ("export", 5, 999)]):
    heapq.heappush(queue, (urgent, order, who, waiting_until))
now = 15
while queue:
    _, _, who, until = heapq.heappop(queue)
    print(f"{who}: {'served' if now < until else 'gone already, skipped'}")
    now += 5
```

::: exercise One change
An answer takes 6 seconds, the places are 90% busy. You shorten the average answer from 300 to 200 tokens, and the time falls to about 4 seconds. How busy are the places now?
---
90% × 4/6 = **60%**. The queue practically disappears. Nobody bought hardware. Shorter answers are the most underrated scaling method.
:::

::: quiz A server handles 10 answers at once, and each takes 5 seconds. What is the most it can handle per second?
- [ ] 10
- [x] 2
- [ ] 50
---
Little's law turned round: 10 places / 5 seconds = 2 per second. And because of law two, plan for about 1.4.
:::

::: recap
- Inside = arrivals × time. One multiplication tells you the size of the problem.
- Waiting explodes near full load. Plan for about 70%.
- Queues need an end, an order and a way out.
- Shorter answers make a server bigger.
:::
