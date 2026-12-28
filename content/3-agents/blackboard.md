---
title: "Pattern: the common board"
lead: Several specialists who never talk to each other, but all write on one board. An idea from the 1970s that has come back.
---
## How detectives work

On the wall hang photos, notes and threads. Whoever has something, pins it up. Whoever sees that they can contribute, does so. Nobody gives orders to anybody. In the 1970s, programs for recognising speech were built like this.

For agents: a **shared store** with facts, and a **control** that decides who comes next, or says "finished".

```sketch w=600 h=210 alt="A board in the middle with facts and open questions. Around it three specialists read and write. A control picks who comes next."
box(200,40,200,130,'',{c:'own',sw:2.6}); text(214,66,'fact: order 1723 late',{size:15.5}); text(214,90,'fact: storm on Tuesday',{size:15.5}); text(214,114,'open: other parcels?',{size:15.5,c:'mut'}); text(214,150,'the board',{size:16,c:'own'}); [['stock',20,30],['carrier',20,130],['weather',460,30]].forEach(([t,x,y])=>{box(x,y,110,46,t,{c:'heap',fill:'heap',tc:'ink',size:18}); arrow([x<200?x+114:456,y+23],[x<200?196:404,y<100?70:140],{both:true})}); box(460,130,110,46,'control',{c:'ref',fill:'ref',tc:'ink',size:18}); arrow([456,150],[404,140],{c:'ref'}); text(515,196,'who is next?',{size:16,c:'ref',anchor:'middle'})
```

```python run type toy
board = {"facts": {}, "open": ["why is 1723 late?"], "log": []}

# each specialist: when can I contribute? and what do I write?
def stock(b):
    if "packed" not in b["facts"]: return {"packed": "Monday 18:00"}
def carrier(b):
    if "packed" in b["facts"] and "scan" not in b["facts"]: return {"scan": "last scan Nagpur, Tuesday 06:00"}
def weather(b):
    if "Nagpur" in b["facts"].get("scan", "") and "storm" not in b["facts"]: return {"storm": "road closed near Nagpur on Tuesday"}
def writer(b):
    if {"scan", "storm"} <= b["facts"].keys(): return {"answer": "The parcel is in Nagpur, held up by a closed road."}

specialists = {f.__name__: f for f in (writer, weather, carrier, stock)}

def control(b, rounds=8):
    for r in range(1, rounds + 1):
        offers = {name: new for name, f in specialists.items() if (new := f(b))}
        if not offers: return "nobody can contribute: a person should look"
        name, new = next(iter(offers.items()))
        b["facts"] |= new; b["log"].append(name)
        print(f"round {r}: {name:<8}-> {new}")
        if "answer" in new: return new["answer"]
    return "limit reached"

print("result:", control(board))
```

Nobody has written down the order. It arises from who can say something at that moment. Tomorrow you add a specialist for customs, without changing anything else.

## What does it bring?

A research group measured it in 2025 on a mathematics test: about the same accuracy as other systems of several agents, but with 4.7 million tokens instead of 13 to 17 million. And if they left out the **control**, the consumption rose to 13.9 million. ([LbMAS](https://arxiv.org/html/2507.01701v1)) [[reported]] So the saving is in the control, not in the board. It is a single study on certain tasks.

::: predict What happens when a specialist writes something wrong on the board?
---
All others build on it. Errors spread faster than in any other pattern. So each entry needs: **who** wrote it, **from which source**, and **how certain**. And it must be possible to correct: never overwrite, but strike out and write new, so that everybody can see it.
:::

## When to use it

- The way is really open, and facts arise in unforeseeable order: searching for causes, investigations, gathering data from many sources.
- Many specialists, of whom only a few are needed each time.

**Not** when you can name the order. Then this is an expensive way to write a [chain](@chaining).

::: exercise A small board for you
You already use blackboards without calling them that. Name two from the daily life of a team.
---
A ticket in which support, development and sales each write what they know. An incident channel with a pinned summary. A shared document "Open questions before the launch". Look at how they work well: somebody tidies up. That is the control.
:::

::: quiz What does the control do?
- [ ] It solves the task itself
- [x] It decides who contributes next and when it is finished
- [ ] It deletes old facts
---
Without it, all of them talk at the same time, and it becomes expensive.
:::

::: recap
- Specialists read and write on a common board.
- A control picks the next one and ends the work.
- Every entry has author, source and certainty.
- For open questions, not for known sequences.
:::
