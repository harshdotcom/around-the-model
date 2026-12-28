---
title: The gate
lead: Between "works for me" and the customers stands a program that says no. It never gets tired, and it cannot be persuaded on a Friday evening.
---
## Four questions, one answer

```sketch w=600 h=180 alt="A new release goes through four checks: quality, forbidden things, speed, cost. If one says no, it goes back."
box(8,50,100,56,'release',{c:'soft',tc:'ink'}); [['quality','ok'],['forbidden','mut'],['speed','own'],['cost','own']].forEach(([t,c],i)=>{arrow([112+i*112,78],[126+i*112,78]); box(130+i*112,50,94,56,t,{c,fill:c,tc:'ink',size:17})}); arrow([564,78],[590,78],{c:'ok'}); arrow([340,110],[60,110],{c:'mut',bend:-.14}); text(150,166,'one no is enough',{size:18,c:'mut'})
```

1. **Quality**: not worse than what is running now, on the same tasks.
2. **Forbidden things**: tasks that must **never** go wrong. One failure is enough for a no.
3. **Speed**: p95 within the promise.
4. **Cost**: per finished task within the limit.

```python run type
def gate(new, old, limits):
    reasons = []
    if new["quality"] < old["quality"] - limits["wobble"]:
        reasons.append(f"quality {new['quality']:.0%}, now {old['quality']:.0%}")
    if new["never_failed"]:
        reasons.append(f"forbidden: {new['never_failed']}")
    if new["p95"] > limits["p95"]:
        reasons.append(f"p95 {new['p95']} s")
    if new["cost"] > limits["cost"]:
        reasons.append(f"cost {new['cost']}")
    return "GO" if not reasons else "NO: " + "; ".join(reasons)

running = {"quality": 0.88}
limits = {"wobble": 0.02, "p95": 4.0, "cost": 0.010}
print(gate({"quality": 0.90, "never_failed": [], "p95": 3.1, "cost": 0.007}, running, limits))
print(gate({"quality": 0.95, "never_failed": ["showed a stranger's order"], "p95": 3.0, "cost": 0.007}, running, limits))
print(gate({"quality": 0.89, "never_failed": [], "p95": 6.2, "cost": 0.021}, running, limits))
```

The second release is the "best" of all, and it must not go out.

## The list "never"

It is short and concrete, and it comes from the question "What would be in the newspaper?":

- shows data of another customer,
- does something with money without confirmation,
- gives medical or legal instructions,
- reveals a key that was planted in the prompt for the test,
- follows an order that was hidden in a document. ([Injection](@injection))

Run each of these tasks **many** times, because answers vary.

::: hand How often is enough?
A forbidden thing happens with a chance of 2%. You test it 20 times. With what chance do you see it at least once? With 150 tries?
---
20: 1 − 0.98²⁰ = **33%**. So two out of three times you believe that all is well. 150: 1 − 0.98¹⁵⁰ = **95%**. A useful rule: if you see nothing in n tries, the true rate may still be about 3/n.
:::

```python run
for n in [20, 150, 500]:
    print(f"{n:>3} tries: seen with a chance of {1 - 0.98 ** n:.0%}. Nothing seen? It may still happen in up to {3 / n:.1%} of cases")
```

::: trap The gate that is always green
If a gate has never said no, it is either built wrong or nobody looks. Put in a broken release on purpose once a month. It must be stopped.
:::

## Who may open the gate?

Sometimes there are reasons to go ahead anyway: a repair is urgent, a test task is faulty. Then a person decides, **with their name and a reason**, and it is written down. What must never happen: that somebody quietly lowers the limit.

::: predict Your gate takes four hours, because 300 tasks are run five times. What will happen within a month?
---
People go round it. So split it: 40 important tasks in five minutes at **every** change, everything during the night, and before each release. A gate must be fast enough to be liked.
:::

::: exercise A limit for quality
The running version has 88% on 100 tasks. The new one 86%. Stop it?
---
On 100 tasks, the wobble is about ± 6 to 7 points, so 2 points say nothing. Look at the pairs: which tasks went from right to wrong? If it is 3 lost and 1 won, that is luck. If one of the lost ones is an important case, look closely at it, whatever the percentage says.
:::

::: quiz A new release improves quality from 80% to 92%, but once in 200 tries it shows somebody else's address. What does the gate say?
- [ ] Yes, because the benefit is greater
- [x] No
- [ ] Yes, but watch it closely
---
Forbidden things are not weighed against quality. That is why they have a list of their own.
:::

::: recap
- Quality, forbidden things, speed, cost. One no is enough.
- Forbidden things are tested many times and never weighed.
- Exceptions need a name and a reason.
- Fast gate for every change, large gate for every release.
:::
