---
title: "Pattern: a person in the loop"
lead: "\"A human will check that\" sounds safe. Whether it is depends on what the person sees, how often they are asked, and what happens if they do not answer."
---
## Four places for a person

```sketch w=600 h=170 alt="Four places along the path of an agent: approving the plan before, confirming single steps, checking the result, and looking at samples afterwards."
line(30,90,570,90,{c:'soft'}); [['before','approve the plan',70],['during','confirm one step',220],['at the end','check the result',370],['later','look at samples',510]].forEach(([a,b,x],i)=>{dot(x,90,['own','mut','ok','ref'][i],14); text(x,60,a,{size:19,anchor:'middle',c:['own','mut','ok','ref'][i]}); text(x,124,b,{size:16,anchor:'middle',c:'soft'})})
```

- **Before**: cheap. One yes for the whole direction.
- **During**: for single dangerous steps: pay, send, delete, publish.
- **At the end**: nothing leaves the house unread. Good for drafts.
- **Later**: samples. For large numbers of harmless cases.

## Asking is a tool

The neatest way: the agent has a tool `ask_person`. It works like any other tool, but the answer comes in ten minutes or tomorrow. So the program must be able to **sleep**. It saves its [state](@agent-state), ends, and goes on when the answer comes.

```python run type
import json, pathlib, time

FILE = pathlib.Path("case-31.json")

def pause(question, step):
    """Write everything down and end. No server waits."""
    FILE.write_text(json.dumps({"step": step, "question": question, "asked": time.time(), "answer": None}))
    return "sleeping"

def resume(answer, by):
    case = json.loads(FILE.read_text())
    if case["answer"]: return f"already answered by {case['answer']['by']}"
    hours = (time.time() - case["asked"]) / 3600
    if hours > 24: return "too old: check again whether the proposal is still right"
    case["answer"] = {"yes": answer, "by": by}
    FILE.write_text(json.dumps(case))
    return f"go on with: {case['step']['tool']}({case['step']['input']})" if answer else "tell the agent: no, find another way"

print(pause("Refund 450 rupees to customer 88 for order 1723?", {"tool": "refund", "input": {"order": 1723, "amount": 450}}))
print(resume(True, "Meera"))
print(resume(True, "Ravi"))
```

The yes belongs to the **exact step** saved there, with its amount. If the agent wants 4,500 tomorrow, that is a new question.

## What must the question look like?

::: predict The screen says: "The agent wants to execute `api_call(endpoint='/v2/tx', body={...})`. Allow?" What does the person do on the 30th time?
---
Click on "Allow". Without reading. This is called alarm tiredness, and it is the main reason why this pattern fails. ([Approvals](@approvals))
:::

A good question can be answered in five seconds:

> **Pay 450 rupees back to Asha (order 1723)?**
> Why: book arrived damaged, photo is there. Rule 4 allows it up to 1,000.
> Cannot be undone.
> **[Yes] [No] [Show the photo]**

Four things: **what** happens, to **whom**, **why**, and whether it can be **undone**.

## No answer is also an answer

What happens when nobody answers? Decide it beforehand. The safe rule: **silence means no**. The step does not happen, the case stays visible, somebody else is asked after an hour. Never: "If nobody objects within ten minutes, it is sent."

::: exercise What needs a person?
A travel agent may: search, reserve for 24 hours free of charge, book, cancel, write to the customer, change the customer's address. Sort: free, ask, never.
---
Free: search, reserve. Ask: book, cancel, write to the customer (at the beginning, later perhaps free for standard messages). Never: change the address; the customer does this themselves. You see: the line does not lie at "important or not", but at "**can it be undone and who is hit**?"
:::

::: quiz Your team answers 300 confirmations per day and says yes to 299. What do you change?
- [ ] Nothing, one hit per day is worth it
- [x] Let harmless cases run freely with samples, and ask only for the few risky ones
- [ ] Employ more people
---
With 299 to 1, nobody is really looking any more. Fewer questions make each one safer.
:::

::: recap
- Before, during, at the end, later: choose according to the risk.
- Asking is a tool. The program sleeps until the answer.
- The question says what, to whom, why, and whether it can be undone.
- Silence means no.
:::
