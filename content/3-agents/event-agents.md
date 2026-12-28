---
title: "Pattern: waiting for events"
lead: Most useful agents do not sit in a chat window. They sleep, wake up when something happens, do a small piece of work, and sleep again.
---
## Who starts?

In a chat, a person starts. Here it is an **event**: a mail arrives, a test fails, it is 7 a.m., a sensor reports 80 degrees.

```sketch w=600 h=180 alt="Events come into a queue. A filter lets few through. An agent handles each and puts the result where people look anyway."
[['mail','soft'],['7:00','soft'],['alarm','soft']].forEach(([t,c],i)=>box(14,20+i*50,70,36,t,{c,tc:'ink',size:17})); arrow([90,88],[118,88]); cells(122,66,['','',''],{cw:26,h:42,c:'own'}); text(161,134,'queue',{size:17,anchor:'middle',c:'own'}); arrow([204,88],[232,88]); box(236,62,86,52,'filter',{c:'ref',fill:'ref',tc:'ink',size:18}); arrow([326,88],[362,88]); box(366,60,90,56,'agent',{c:'heap',fill:'heap',tc:'ink'}); arrow([460,88],[492,88]); text(498,82,'a ticket,',{size:17}); text(498,104,'a draft',{size:17}); arrow([279,118],[279,154],{c:'dim'}); text(292,160,'most of them: nothing to do',{size:16,c:'soft'})
```

What changes? Three things, and all three are ordinary software engineering:

1. **An event can come twice.** Queues promise "at least once", not "exactly once".
2. **A thousand can come at the same time.** After a power cut, all sensors report.
3. **Nobody is watching.** Errors must announce themselves.

```python run type
import collections, time

class Inbox:
    def __init__(self, per_minute=3):
        self.seen, self.recent, self.per_minute = set(), collections.deque(), per_minute
        self.count = collections.Counter()

    def take(self, event, now):
        if event["id"] in self.seen:
            return self.note("twice, ignored")
        self.seen.add(event["id"])
        if event["kind"] not in ("invoice", "alarm"):       # filter with ordinary code, before any model
            return self.note("not for us")
        while self.recent and now - self.recent[0] > 60: self.recent.popleft()
        if len(self.recent) >= self.per_minute:
            return self.note("too many: one summary for all")
        self.recent.append(now)
        return self.note("agent starts")

    def note(self, what):
        self.count[what] += 1
        return what

box = Inbox()
events = [{"id": 1, "kind": "invoice"}, {"id": 1, "kind": "invoice"}, {"id": 2, "kind": "newsletter"}]
events += [{"id": 100 + i, "kind": "alarm"} for i in range(40)]         # a sensor goes mad
for second, e in enumerate(events):
    box.take(e, now=second)
print(dict(box.count))
```

40 alarms, 2 runs of the agent, and one summary for the rest. Without this limit: 40 parallel agents that all look into the same fault, and 40 messages at night.

::: trap An agent that wakes itself up
An agent answers mails. The other side has an agent too, which answers mails. Or: your agent writes a ticket, and "new ticket" is an event that starts your agent. **Mark** what the agent has made and never let it react to its own marks. And limit the number of rounds per conversation.
:::

## Do not be a nuisance

The best agents of this kind are silent most of the time. A rule: they report when somebody can **do** something **now**. Everything else goes into a daily summary. Measure how many of the messages somebody reacted to. If it is less than half, people will soon read none.

::: predict The 7 a.m. agent has reported "All fine" every day for three months. Then nothing comes for a week. Who notices?
---
Probably nobody. "No message" looks like "nothing to report". So something **else** has to check that the agent ran at all: a simple timer that raises an alarm when the last run was more than 25 hours ago. This is called a dead man's switch.
:::

## Whose text is that?

A mail as an event is text from a **stranger**. It starts an agent which has tools. This is the most dangerous combination in the whole course. An agent that reads mails should be able to write a draft, but not send anything by itself. Part 5 explains why, starting with [the risks](@agent-risks).

::: exercise From chat to event
Take a chat agent "Ask me about your stock". Which event version would be more useful?
---
"When the stock of an item will last less than the delivery time plus 5 days, write a proposal for an order and put it before the buyer, with the calculation." The person no longer has to think of asking. That is usually the real gain.
:::

::: quiz A queue delivers the same event twice. Whose task is it to deal with that?
- [ ] The queue's
- [x] The receiver's: remember the number and do it only once
- [ ] The model's
---
Most queues deliver at least once. Your code has to be able to live with that. More in [Durable work](@durable).
:::

::: recap
- Events instead of chat: sleep, wake, do little, sleep.
- Recognise duplicates, filter with code, limit the flood.
- Report only when somebody can act.
- An event can carry a stranger's text.
:::
