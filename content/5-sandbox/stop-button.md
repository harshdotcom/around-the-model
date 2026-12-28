---
title: The stop button and the black box
lead: At 2 a.m., your agents do something strange. How long does it take until all of them stand still? If you do not know, the answer is "too long".
---
## Three buttons

1. **Stop this run.**
2. **Stop all runs of this kind** (this agent, this version, this customer).
3. **Stop everything**, and nothing new starts.

And for each: **who** may press it, where it is, and what happens to the half-finished work.

```sketch w=600 h=180 alt="A stop has to reach every layer: the queue, the loop, the running tool, and the passes."
box(14,60,96,60,'STOP',{c:'mut',fill:'mut',tc:'ink',size:24}); [['queue: starts nothing new',14],['loop: no next step',54],['tool: broken off or finished',94],['passes: no longer valid',134]].forEach(([t,y],i)=>{box(230,y,240,32,t,{c:i==3?'ok':'ref',fill:i==3?'ok':undefined,tc:'ink',size:16.5}); arrow([114,90],[226,y+16],{c:'mut'})}); text(484,148,'holds even if',{size:15,c:'ok'}); text(484,167,'the rest hangs',{size:15,c:'ok'})
```

The lowest line is the most important. The other three need the **cooperation** of your program. If it hangs or has been hijacked, it does not cooperate. If the [pass](@agent-identity) is revoked at the service, then it does not matter what the agent does. So a stop button must also work **from outside**.

```python run type vary
import threading, time

class Switch:
    def __init__(self): self.off = {}
    def stop(self, scope, why): self.off[scope] = why
    def says_no(self, run): return next((f"stopped ({s}): {self.off[s]}" for s in (run["id"], run["agent"], "all") if s in self.off), None)

switch, report, services = Switch(), {}, []
def service(run, what):                                     # the service asks too, not only the agent
    if no := switch.says_no(run): raise PermissionError(no)
    services.append((run["id"], what))

def agent(run, polite=True):
    for step in range(1, 100):
        if polite and (no := switch.says_no(run)): report[run["id"]] = f"step {step}: {no}, tidied up"; return
        try: service(run, f"step {step}")
        except PermissionError as e: report[run["id"]] = f"step {step}: the service refused: {e}"; return
        time.sleep(0.02)

runs = [{"id": "r1", "agent": "helper"}, {"id": "r2", "agent": "helper"}, {"id": "r3", "agent": "reporter"}]
threads = [threading.Thread(target=agent, args=(r, r["id"] != "r2")) for r in runs]          # r2 ignores the button
[t.start() for t in threads]
time.sleep(0.1); start = time.time(); switch.stop("helper", "sends strange mails")
[t.join() for t in threads[:2]]; print(f"both helpers stopped after {time.time() - start:.2f} s")
switch.stop("all", "end of the day"); threads[2].join()
for k, v in sorted(report.items()): print(k, "|", v)
```

r2 did not listen to the button. The service stopped it all the same.

## Automatic stops

People are asleep at 2 a.m. So numbers press the button:

- more money per hour than ever before;
- more refused requests at the [door](@egress) than usual (somebody is looking for a hole);
- more **identical** actions: 40 mails with the same text;
- a planted **trap** was touched: a record or a key that no honest run ever needs.

::: trap Money arrives late
Many cloud providers show costs only after hours. In May 2026, an agent with full rights ran up more than 6,500 dollars within about a day. ([InfoQ](https://infoq.com/news/2026/07/ai-agents-billing-guardrails/)) [[reported]] So count **yourself**, at every call, and stop at your own limit. A warning by mail from the provider is not a brake.
:::

## The black box

In an aeroplane, the recorder survives the crash. For agents, that means: the log lies **outside** the box, can only be appended, and nobody, not even the agent, can change it afterwards unnoticed. A simple means is a chain: each entry contains the fingerprint of the one before.

```python run type
import hashlib, json
log = []
def mark(before, event): return hashlib.sha256((before + json.dumps(event)).encode()).hexdigest()[:16]
def add(event):
    before = log[-1]["print"] if log else "start"
    log.append({"event": event, "print": mark(before, event)})
def intact():
    before = "start"
    for i, e in enumerate(log):
        if e["print"] != mark(before, e["event"]): return f"changed at entry {i}"
        before = e["print"]
    return "intact"
for e in ["run 8841 for asha", "read order 1723", "refund 45000", "end"]: add(e)
print(intact()); log[2]["event"] = "refund 450"; print(intact())
```

The chain shows **that** something was changed, not what it was. Whoever can rewrite the whole chain could also recompute it. So put the last fingerprint into a different system at regular intervals.

::: predict After the stop: what is the first question, and why is it not "Why did it do that?"
---
"**What has it done?**" Which mails are out, which records changed, which keys were in reach? This decides what has to be done immediately: warn customers, revoke keys, restore data. The why can wait until the morning. ([Rolling back](@rollback))
:::

::: exercise A drill
Plan a stop drill of 15 minutes for your team.
---
In the test system: "Agent X is sending wrong mails." Measure: minutes until somebody knows **where** the button is. Until everything stands still. Until you have the list of the last 100 actions. Perhaps you find out that the only person with access is on holiday. This is exactly what a drill is for.
:::

::: quiz Which stop works even if the agent has been hijacked?
- [ ] A message in the context: "Please stop"
- [ ] The loop checks a mark before each step
- [x] The services no longer accept its pass
---
All three make sense. But only the third does not need its cooperation.
:::

::: recap
- Stop one, a kind, all. Practise it.
- Stop at the services too, not only in the loop.
- Numbers press the button when people sleep. Count costs yourself.
- The log lies outside, only grows, and is chained.
:::
