---
title: Measure your own server
lead: How many users can it carry? One evening with a load test replaces every estimate. We build the tool in thirty lines.
---
## What we want to know

Send 1, 4, 16, 32 and 64 requests at the same time, and note three things for each: time to first token, tokens per second for one user, and all together.

```sketch w=600 h=210 alt="Two curves over the number of users: the total rises and then stays flat, the waiting time is flat and then rises. The working point is where the waiting time starts to rise."
arrow([50,170],[570,170],{c:'soft'}); arrow([50,170],[50,14],{c:'soft'}); shape('path',['M50 165 C160 60 240 52 540 48'],{c:'ok',sw:3}); shape('path',['M50 158 C240 158 300 150 380 100 S470 30 490 18'],{c:'mut',sw:3}); text(66,62,'tokens, together',{size:17,c:'ok'}); text(496,30,'waiting',{size:17,c:'mut'}); line(290,170,290,20,{c:'own',sw:2.4,dash:true}); text(284,34,'your working point',{size:17,c:'own',anchor:'end'}); text(500,196,'users at once',{size:17,anchor:'middle',c:'soft'})
```

## The tool

It runs against our stand-in, which has 16 seats and invented speeds. Later you only change the address, and it measures a real server.

```python run type vary use=standin
import json, statistics, threading, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
import standin

server = standin.serve(0)
threading.Thread(target=server.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{server.server_address[1]}/v1/chat/completions"
rules = "Orders leave the warehouse within two days and arrive three days later in every large city of the country. " * 5
BODY = json.dumps({"stream": True, "messages": [{"role": "system", "content": rules}, {"role": "user", "content": "When do orders arrive?"}]}).encode()

def one(_):
    start, first, tokens = time.time(), None, 0
    with urllib.request.urlopen(urllib.request.Request(URL, BODY), timeout=60) as answer:
        for line in answer:
            if line.startswith(b"data: {"):
                first = first or time.time() - start
                tokens += 1
    return first, tokens, time.time() - start

print("users  p50 first   p95 first   tokens/s each   together")
for users in [1, 4, 16, 32, 64]:
    begin = time.time()
    with ThreadPoolExecutor(users) as pool:
        rows = list(pool.map(one, range(users * 3)))
    took = time.time() - begin
    firsts = sorted(r[0] for r in rows)
    each = statistics.mean(r[1] / (r[2] - r[0] + 1e-9) for r in rows)
    print(f"{users:>5}{firsts[len(firsts) // 2] * 1000:>8.0f} ms{firsts[int(len(firsts) * 0.95) - 1] * 1000:>9.0f} ms{each:>13.0f}{sum(r[1] for r in rows) / took:>13.0f}")
```

Up to 16 users nobody waits. Beyond that the total no longer grows, and only the waiting does. **16 is the capacity of this server**, no matter how patiently 64 people ask. (In a real server the speed of each one also falls gradually, because the steps get longer. Our toy does not imitate this.)

## Do it properly

- **Real lengths.** Take 200 real requests. A test with "Hello" measures nothing.
- **Do not send the same text each time**, or you measure the [prefix cache](@paged-cache). Do it once with it and once without.
- **Warm up.** Throw away the first minute.
- **Measure from outside**, where your users are, and once directly at the server. The difference is the network and the front door.
- **Long enough.** At least ten minutes at the point you plan to use. Some problems need time.

::: trap The polite tester
Our tool waits for an answer before each "user" asks again. If the server becomes slow, the tool asks less often, and so protects the server. Real people do not. They keep coming. So also test with a fixed number of **new requests per second**, whether or not the old ones are done.
:::

```python run type
def queue_after(minutes, arrive_per_second, serve_per_second):
    return max(0.0, (arrive_per_second - serve_per_second) * 60 * minutes)

for rate in [4.0, 5.0, 5.5, 6.0]:
    print(f"{rate} arrive, 5 are served per second: after 10 minutes {queue_after(10, rate, 5.0):.0f} are waiting")
```

A little too much load is not a little slower. It is a queue that grows without end.

::: predict Your promise: first token below 1 second for 95%. The table of a real server shows for p95: 8 users 0.3 s, 16 users 0.6 s, 24 users 1.1 s, 32 users 2.9 s. How many users do you plan per server?
---
The limit lies just below 24. For the plan, take about **16 to 18**: a server at the limit cannot absorb a wave, and one may fail, whose users then come to the others.
:::

::: exercise Write the result down
What belongs on the page with the result, so that somebody can compare it in half a year?
---
Date, model with its exact version and bits, server program with version and all settings, card, lengths in and out, cache on or off, number of users, duration, and the table. Without these, "120 tokens per second" is a rumour.
:::

::: quiz The total no longer rises, but the waiting time does. What does this mean?
- [x] The server is full
- [ ] The network is broken
- [ ] The model is too small
---
More users now only change who waits, not how much gets done.
:::

::: recap
- Rising number of users, three measurements each.
- The working point is where waiting starts to grow, minus a reserve.
- Real lengths, warmed up, long enough, with and without cache.
- Also test with a fixed rate of arrivals.
:::
