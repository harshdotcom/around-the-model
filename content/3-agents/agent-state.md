---
title: What the agent knows, and where it lies
lead: If the server restarts in the middle of step 14, what is left? The answer depends on one decision: is the truth in the conversation, or in a store outside?
---
## Two kinds of state

- **The story**: everything that has happened, in order. Task, calls, results.
- **The facts of the task**: a small form that shows where we stand. "Customer: 88. Order: found. Refund: proposed, not confirmed."

If you keep only the story, then the model has to find out from 40 pages in each step where it stands. If you keep only the form, nobody can later say **why**.

```sketch w=600 h=200 alt="A long list called the story, which only grows, and beside it a small form with the current facts, computed from the story."
[0,1,2,3,4].forEach(i=>box(20,24+i*32,240,26,['task','find_order -> found','check_rules -> allowed','propose refund 450','person: yes'][i],{c:'soft',tc:'ink',size:15,align:'left'})); text(20,196,'the story: only grows',{size:17,c:'soft'}); arrow([270,100],[340,100],{c:'ref'}); box(346,40,230,110,'order: 1723\nrefund: 450\nconfirmed: yes\nnext: pay',{c:'own',fill:'own',tc:'ink',size:17}); text(346,176,'the form: where we stand',{size:17,c:'own'})
```

## The form can be computed from the story

If every event is written down, then the state is simply: start with nothing, and apply one event after the other. That sounds like more work. It gives you three things for free.

```python run type
import json, pathlib

LOG = pathlib.Path("run-7.jsonl")

def write(event):
    with LOG.open("a") as f:
        f.write(json.dumps(event) + "\n")          # first write, then act on it

def state():
    s = {"order": None, "refund": None, "confirmed": False}
    for line in LOG.read_text().splitlines():
        e = json.loads(line)
        if e["what"] == "order_found": s["order"] = e["number"]
        if e["what"] == "refund_proposed": s["refund"], s["confirmed"] = e["amount"], False
        if e["what"] == "confirmed": s["confirmed"] = True
    return s

def next_step(s):
    if not s["order"]: return "find the order"
    if not s["refund"]: return "propose a refund"
    return "pay" if s["confirmed"] else "wait for a person"

write({"what": "order_found", "number": 1723})
write({"what": "refund_proposed", "amount": 450})
print(state(), "->", next_step(state()))
# the program is switched off here, and started again on another computer ...
write({"what": "confirmed", "by": "Meera"})
print(state(), "->", next_step(state()))
```

1. **Restart**: after a crash, read the log and go on. ([Durable work](@durable))
2. **Look back**: you see every state at every moment.
3. **Try again from the middle**: copy the log up to step 9 and let the agent choose differently.

::: predict In `refund_proposed`, `confirmed` is set back to `False`. Why is this line important?
---
The person said yes to 450. If the agent then changes the proposal to 4,500, the old yes must not count. A confirmation always belongs to **exactly one** proposal. This error has happened in real systems, and it is invisible in the story.
:::

## Where does it lie?

| Place | Survives | For |
|---|---|---|
| Memory of the program | Nothing | Experiments |
| A file or a database | Restart, other server | Every real run |
| The [context](@context-window) | Only this call | What the model needs **now** |

The context is a **copy**, made fresh for each call from the log. Then you can also shorten it without losing anything. ([Compaction](@compaction))

::: idea The model is a function
Good designs treat the agent as a function without memory: it gets the state and returns the next step. All memory lies outside. Then you can stop, move, test and repeat it.
:::

::: exercise Two at the same time
Two servers read the same log and both see "next: pay". What happens, and what prevents it?
---
Both pay. Prevent it: before acting, a server writes "I am doing step 5" with a condition that only the first one can meet (a database can do this in one operation). And the payment itself carries a [number that makes it happen only once](@durable).
:::

::: quiz Why keep the story and not just the current form?
- [ ] It saves memory
- [x] To be able to explain, repeat and repair afterwards
- [ ] The model needs the whole story in every step
---
The model needs only an extract. The people who search for a mistake need everything.
:::

::: recap
- The story only grows. The form shows where we stand.
- Write the event down first, then act.
- The context is a copy, not the truth.
- A confirmation belongs to exactly one proposal.
:::
