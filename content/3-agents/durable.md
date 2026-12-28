---
title: Durable work
lead: An agent works for 40 minutes. In minute 31 the server restarts. Does it begin again, and does it pay the invoice a second time?
---
## Two promises you need

1. **Nothing is lost**: after a restart it goes on where it stopped.
2. **Nothing happens twice**: a payment is a payment, even if the step is repeated.

The first is easy with a log. The second is the interesting one.

```sketch w=600 h=180 alt="Five steps on a line. Steps one to three are saved. The server falls over in step four. After the restart, steps one to three are read from the log and only step four runs again."
[0,1,2,3,4].forEach(i=>{const x=30+i*90; box(x,20,66,40,String(i+1),{c:i<3?'ok':i==3?'mut':'dim',fill:i<3?'ok':i==3?'mut':undefined,tc:'ink'}); if(i<4) arrow([x+68,40],[x+88,40])}); cross(333,40,12); text(490,46,'power off',{size:17,c:'mut'}); [0,1,2,3,4].forEach(i=>{const x=30+i*90; box(x,110,66,40,i<3?'read':String(i+1),{c:i<3?'soft':'ok',fill:i<3?undefined:'ok',tc:'ink',size:i<3?16:20,dash:i<3}); if(i<4) arrow([x+68,130],[x+88,130])}); text(490,136,'goes on',{size:17,c:'ok'})
```

## Replaying

Every result is saved under the number of its step. After a restart the program runs **from the beginning**, but finished steps are not carried out, they are read.

```python run type
import json, pathlib

class Durable:
    def __init__(self, name):
        self.file = pathlib.Path(f"{name}.jsonl"); self.n = 0
        self.saved = [json.loads(l) for l in self.file.read_text().splitlines()] if self.file.exists() else []
        self.really = 0

    def step(self, name, do):
        i, self.n = self.n, self.n + 1
        if i < len(self.saved):
            assert self.saved[i]["name"] == name, "the program has changed since the start of this run"
            return self.saved[i]["result"]
        result = do(); self.really += 1
        with self.file.open("a") as f: f.write(json.dumps({"name": name, "result": result}) + "\n")
        return result

def job(run, crash_at=None):
    order = run.step("find order", lambda: {"number": 1723, "amount": 450})
    text = run.step("model: write mail", lambda: "Dear Asha, your money is on its way.")
    if crash_at == 2: raise RuntimeError("power off")
    paid = run.step("pay", lambda: f"paid {order['amount']}")
    return f"{paid}, mail: {text}"

first = Durable("job-9")
try: job(first, crash_at=2)
except RuntimeError as e: print(f"{e} after {first.really} real steps")
second = Durable("job-9")
print(job(second), f"| real steps now: {second.really}")
```

The expensive model call was made **once**. That also matters because a second call could give a **different** text, and then the rest of the story would no longer fit.

::: trap Everything unpredictable belongs in a step
Time, chance, model calls, web requests: if they are outside a step, the replay takes another path. The `assert` in the code recognises this: the program has changed since the start. This is why running jobs need to finish with **their** version. ([Deploying agents](@agent-deploy))
:::

## The gap in the middle

Look closely: `do()` pays. Then the log is written. What if the power fails **exactly in between**? Then it is paid, but not in the log. After the restart: paid again.

You cannot close this gap from your side. The **receiver** has to help. You send along a number that stays the same when the step is repeated: the **idempotency key**.

```python run type
bank = {}
def pay(key, amount):
    if key in bank: return f"already done: {bank[key]}"      # same key: same answer, no second payment
    bank[key] = f"receipt {len(bank) + 1} for {amount}"
    return bank[key]

key = "job-9/step-3"                        # from the job and the step, NOT from chance or the time
print(pay(key, 450)); print(pay(key, 450)); print(len(bank), "payment")
```

Large payment services offer exactly this. If a service does not: first **ask** ("is there already a refund for 1723?"), then act, and leave the remaining doubt to a person.

## Do you have to build this yourself?

No. There are finished engines: Temporal, Restate, DBOS, Inngest, and agent frameworks with saved states such as LangGraph. ([Numbers sheet](@numbers)) They all do what the 20 lines above do, plus operation across many servers, timers and a view of all runs. Start with a table in your database if you have few runs.

::: exercise Which need a key?
(a) search the web, (b) write a file with a fixed name, (c) add a row to a table, (d) send an SMS, (e) set the status to "paid".
---
(a) no, only costs a little. (b) no: the second time gives the same file. (c) **yes**, otherwise two rows. (d) **yes**. (e) no: setting twice changes nothing. The rule: "**set** to" is harmless, "**add**" and "**send**" are not.
:::

::: quiz Where does the idempotency key come from?
- [ ] A new random number at each try
- [x] From the job and the step, so that a repetition has the same key
- [ ] From the current time
---
If it were new at each try, the receiver would take it for a new payment.
:::

::: recap
- Save every result, replay after a restart.
- Unpredictable things always belong in a step.
- Effects outside need a key that stays the same.
- Finished engines exist. The idea fits in 20 lines.
:::
