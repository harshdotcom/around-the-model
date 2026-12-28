---
title: Falling and getting up
lead: A person who gets an error tries something else. An agent without help tries the same thing forty times. The harness has to teach it to give up in the right way.
---
## Four kinds of errors

The answer depends on **whose** error it is.

| Kind | Example | Who acts? |
|---|---|---|
| **Passing** | Network is gone, server is busy | Harness: wait and repeat. The model hears nothing of it |
| **Wrong use** | Missing field, wrong date | Model: read the message, correct |
| **Dead end** | This way does not work | Model: another way, after a hint |
| **Final** | No permission, money used up | Stop and tell a person |

```python run type
import random

class Passing(Exception): pass
class WrongUse(Exception): pass
class Final(Exception): pass

def call(tool, args, rng, tries=4):
    """Passing errors are solved here. The others come back as text or end the run."""
    waited = 0.0
    for i in range(tries):
        try: return {"ok": True, "text": tool(**args), "waited": round(waited, 1)}
        except Passing: waited += min(30, 2 ** i) * (0.5 + rng.random())      # 1, 2, 4 ... seconds, with some chance
        except WrongUse as e: return {"ok": False, "text": f"error: {e}. Correct the input."}
        except Final as e: return {"ok": False, "stop": True, "text": f"stop: {e}"}
    return {"ok": False, "text": f"error: not reachable after {tries} tries. Go on without it or say that it is missing."}

shaky = iter([Passing(), Passing(), "42 orders"])
def count_orders():
    x = next(shaky)
    if isinstance(x, Exception): raise x
    return x
def refund(amount):
    if amount == "all": raise WrongUse("amount must be a number")
    raise Final("this account may not pay out")

rng = random.Random(1)
print(call(count_orders, {}, rng)); print(call(refund, {"amount": "all"}, rng)); print(call(refund, {"amount": 5}, rng))
```

The time is only added up here and not really waited. The bit of chance matters: otherwise 500 agents come back at exactly the same second.

::: trap Repeating what changes something
A search may be repeated without a thought. A **payment** only with a key against double execution. ([Durable work](@durable)) If a changing call ends with "time is up", you do **not know** whether it happened. First look, then repeat.
:::

## Out of the dead end

Three failures of the same kind, and the harness intervenes:

```python run type
def coach(errors):
    """What the harness adds to the context, depending on how often the same thing has failed."""
    same = 0
    for e in reversed(errors):
        if e != errors[-1]: break
        same += 1
    if same < 2: return None
    if same == 2: return "This failed the same way twice. Before you try again, write down what you believe the cause is."
    if same == 3: return "Three times the same. This way is closed. Go back to the last good state and choose another way."
    return "STOP. Report: what was tried, what the error says, what a person has to decide."

errors = []
for e in ["import failed", "import failed", "import failed", "import failed"]:
    errors.append(e); print(len(errors), "->", coach(errors))
```

## Back to a good state

After ten failed attempts, the work is often **worse** than before: half-finished changes, traces everywhere. So the harness saves a **checkpoint** after each success. "Go back" then means: files as at step 12, and in the context one line: "Way A tried, failed because of X."

```sketch w=600 h=160 alt="A path with checkpoints 1, 2, 3. After 3 it goes wrong three times. Back to 3 with one line of what was learned, then another way."
[60,170,280].forEach((x,i)=>{dot(x,80,'ok',20); text(x,54,'good '+(i+1),{size:16,c:'ok',anchor:'middle'}); if(i<2) arrow([x+14,80],[x+96,80],{c:'ok'})}); arrow([292,74],[350,30],{c:'mut'}); arrow([354,30],[404,50],{c:'mut'}); arrow([408,50],[458,26],{c:'mut'}); cross(474,24,9); text(492,30,'way A',{size:17,c:'mut'}); arrow([462,40],[296,84],{c:'own',bend:.2}); text(400,104,'back, with one line learned',{size:15.5,c:'own'}); arrow([290,92],[400,136],{c:'ok'}); text(410,142,'way B',{size:17,c:'ok'})
```

::: predict Why not leave all ten failed attempts in the context, so that it learns from them?
---
Because models **continue** what they see. Ten failed attempts in the same style make the eleventh in this style more likely. One line with the cause is enough for learning. The rest is ballast.
:::

::: exercise Sort these
(a) "429 too many requests", (b) "column prise does not exist", (c) "tests fail, but only on Mondays", (d) "password expired", (e) "disk full".
---
(a) passing: wait, and slow all agents down. (b) wrong use: the message should also give the existing columns. (c) dead end and a hint at time in the test: note the cause, do not repeat. (d) final: a person. (e) final for the agent, unless its **own** temporary files filled the disk; then it may delete precisely those.
:::

::: quiz The network was gone for two seconds. What should the model learn about it?
- [ ] Everything, for the sake of honesty
- [x] Nothing, the harness repeats it quietly and writes it in the log
- [ ] It should decide itself how long to wait
---
Spare the context for things that the model can decide.
:::

::: recap
- Four kinds: passing, wrong use, dead end, final.
- Repeat with waiting time and a little chance, but never payments blindly.
- After three equal errors, change the way.
- Checkpoints, and one line about what was learned.
:::
