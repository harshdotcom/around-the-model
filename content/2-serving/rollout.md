---
title: Let the new one in slowly
lead: No test is like real people. So let the new version work in the shadow first, then for one in twenty, and only then for everybody.
---
## Step one: the shadow

Real questions go to **both** versions. The customers see only the old answer. The new one is recorded.

```sketch w=600 h=180 alt="A question goes to the old version, whose answer the customer sees, and at the same time to the new version, whose answer is only stored and compared."
box(10,60,96,50,'question',{c:'soft',tc:'ink',size:18}); arrow([110,78],[186,48]); arrow([110,92],[186,130],{c:'soft'}); box(190,22,130,50,'old version',{c:'ref',fill:'ref',tc:'ink',size:18}); box(190,106,130,50,'new version',{c:'heap',fill:'heap',tc:'ink',size:18}); arrow([324,47],[416,47],{c:'ok'}); text(424,53,'customer',{size:19,c:'ok'}); arrow([324,131],[416,131],{c:'soft'}); text(424,128,'only stored,',{size:17,c:'soft'}); text(424,150,'then compared',{size:17,c:'soft'})
```

You learn how it behaves with real questions, and what it costs. It harms nobody, **as long as the new version may not act**. A shadow that sends e-mails is no shadow. For [agents](@agent-deploy), all tools that change something must be replaced by pretended ones.

## Step two: one in twenty

This is called a **canary**, after the birds miners once took along. Three rules:

1. The **same** person always gets the same version. Otherwise the assistant changes its character in the middle of a conversation.
2. Compare at the **same time**. Monday against Sunday says nothing.
3. The limits at which it is taken back are set **before**.

```python run type
import hashlib, random
random.seed(11)

def version(user, share):
    """The same person always lands in the same place between 0 and 99."""
    place = int(hashlib.sha256(user.encode()).hexdigest(), 16) % 100
    return "new" if place < share else "old"

users = [f"user-{i}" for i in range(4000)]
print("new version gets", sum(version(u, 5) == "new" for u in users), "of 4000 users")
print("same user, asked three times:", {version("user-17", 5) for _ in range(3)})
print("nobody goes back when the share grows:", all(version(u, 25) == "new" for u in users if version(u, 5) == "new"))

bad = {"old": 0.04, "new": 0.09}                       # hidden truth: the new one is worse
seen = {"old": [], "new": []}
for hour in range(1, 13):
    for u in random.sample(users, 1000):
        v = version(u, 5)
        seen[v].append(random.random() < bad[v])
    old, new = (sum(seen[v]) / len(seen[v]) for v in ("old", "new"))
    if len(seen["new"]) >= 200 and new > old + 0.03:
        print(f"hour {hour}: complaints {new:.1%} against {old:.1%} -> back to 0%")
        break
```

Fewer than 200 people saw the worse version, instead of 4,000. That is the whole point.

## Step three: in stages

5%, 25%, 50%, 100%, with a break at each stage that includes at least one **normal working day**. Some mistakes only appear at the end of the month, at night or with large customers.

::: predict The new version is faster, so people ask more questions. The costs rise by 30%. Is that a failure?
---
Perhaps it is a success. So look at cost per **finished task**, and at whether people reach their goal, not only at the sum. But the budget must know in advance.
:::

## What to watch

- Complaints, thumbs down, "talk to a person".
- **Repeated questions**: whoever asks the same thing in other words did not get an answer. This is the most honest signal, because nobody has to press a button for it.
- Errors, p95, cost per task, length of the answers.
- Refused actions and stops at the [gate for tools](@permissions).

::: trap Too little time
At 5% of 200 visitors a day, 10 people see the new version. You cannot learn anything from 10. With little traffic, a large eval and a week in the shadow are worth more than a canary.
:::

::: exercise Your limits
For the support assistant of Kaveri Books, write down three conditions under which the new version is taken back **automatically**.
---
For example: (1) "Talk to a person" more than 3 percentage points above the old version, from 300 conversations on. (2) A single case from the list "never". (3) p95 above 6 seconds for 10 minutes. The second one has no waiting time and no percentage.
:::

::: quiz Why does the same person always get the same version?
- [ ] To save computing time
- [x] So that a conversation stays consistent and the comparison is clean
- [ ] Because the law demands it
---
And with the trick above, nobody has to store who got what.
:::

::: recap
- Shadow: real questions, no effect.
- Canary: a small, fixed group, compared at the same time.
- Set the limits for going back before the start.
- With little traffic, rely on evals and the shadow.
:::
