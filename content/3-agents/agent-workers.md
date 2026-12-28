---
title: Agents in operation
lead: A web request takes 200 milliseconds, an agent 20 minutes. If you treat it like a web request, you lose it. So you need workers, queues and a place where the user can see how it is going.
---
## Accept, work, report

```sketch w=600 h=206 alt="The user sends a task to the API and gets a number at once. The task goes into a queue. Workers take it, write progress into a store. The user looks there."
person(34,82); box(100,40,90,50,'API',{c:'ref',fill:'ref',tc:'ink'}); arrow([62,58],[96,58]); arrow([96,78],[62,78],{c:'ok'}); text(78,112,'"run 31"',{size:16,c:'ok',anchor:'middle'}); arrow([194,65],[226,65]); cells(230,44,['','','',''],{cw:26,h:42,c:'own'}); text(282,112,'queue',{size:17,c:'own',anchor:'middle'}); arrow([338,65],[372,65]); [0,1,2].forEach(i=>box(376+i*8,36+i*8,110,44,'',{c:'heap',fill:'heap'})); text(447,79,'worker',{size:19,anchor:'middle'}); arrow([440,102],[440,140]); box(376,144,130,40,'progress',{c:'own',tc:'ink',size:18}); arrow([372,166],[44,130],{c:'ok',bend:.12,back:true}); text(90,196,'the user looks here, at any time',{size:16,c:'soft'})
```

1. The interface accepts the task, writes it down and answers **at once** with a number.
2. A worker fetches it from the queue.
3. It writes every step into the [log](@agent-state).
4. The user's screen reads the log, live or an hour later, on another device.

If the user closes the browser, the agent goes on. If a worker dies, another one takes over. ([Durable work](@durable))

## How many workers?

An agent is mostly **waiting**: for the model, for tools. So a worker can look after many runs at the same time, as long as the tools are light. The real limits are others.

```python run type
runs_per_hour = 600
minutes_per_run = 8
at_once = runs_per_hour * minutes_per_run / 60           # Little's law again
print(f"running at the same time: {at_once:.0f}")

per_run = {"model calls per minute": 4, "tokens per minute": 30_000, "sandboxes": 1, "memory in GB": 0.5}
limits = {"model calls per minute": 1_000, "tokens per minute": 2_000_000, "sandboxes": 200, "memory in GB": 64}
for name, each in per_run.items():
    need, have = at_once * each, limits[name]
    print(f"{name:<24}{need:>12,.0f} of {have:>10,}  {need / have:>5.0%} {'<- too little!' if need > have else ''}")
print("possible at once:", int(min(limits[n] / per_run[n] for n in per_run)))
```

The bottleneck is almost always the **tokens per minute** of the model provider, not your servers. More workers would only make more of them wait.

::: predict What happens if you start all 80 anyway, although only 66 fit?
---
The provider refuses some calls ("too many requests"). Agents wait and try again, hold their sandboxes meanwhile, everything becomes slower for **all**. Better: 60 run at full speed, and 20 wait visibly in the queue: "You are number 3."
:::

## Fair queues

One customer throws in 5,000 tasks. Without rules, all others wait until tomorrow. Three simple means:

- **Two queues**: people who are waiting, and work for the night.
- **At most N running per customer.**
- **Take in turn**: one from each customer, not simply the oldest.

## What the user needs to see

Not the thoughts of the model, but: **what is happening now**, what has been **done**, what it **waits** for, and a button **Stop**. A run without a sign of life for more than a minute feels broken.

::: exercise Stop!
The user presses "Stop" while a tool is running. What must happen, in which order?
---
1. Mark in the store: "stop requested". 2. The worker checks this mark **before every step** and does not start a new one. 3. A running tool is cancelled if it can be cancelled safely; a payment that has started is finished. 4. Tidy up the sandbox. 5. Report: "Stopped after step 7. Done: a, b. Not done: c. Nothing was sent." The report is the part that is usually forgotten. More: [Stop button](@stop-button).
:::

::: quiz What usually limits the number of agents running at once?
- [ ] The processor of the workers
- [x] The tokens per minute of the model
- [ ] The size of the queue
---
This is why the number of runs allowed at once is a setting that follows the model limit.
:::

::: recap
- Accept at once, work in the background, show progress from a store.
- Count: runs per hour × duration = running at the same time.
- The narrowest limit decides, mostly tokens per minute.
- Fair queues and a stop with a report.
:::
