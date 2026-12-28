---
title: The blast radius
lead: Do not ask "will it go wrong?" Ask "if it goes wrong, how far does it reach?" You can calculate this distance, and make it smaller.
---
## An exercise in thinking

Imagine that your agent is **malicious** from this second on. Not mistaken, malicious, clever and fast. What can it reach within an hour?

- Everything that the user's account may **read**: home folder, keys, browser data, mails.
- Everything that it may **write or delete**.
- Everything that these keys open **next**: cloud, code, bank.
- Everything on the **network**: printer, database, the colleague's computer.

This is the **blast radius**. You do not calculate with the good intentions of the agent but with its possibilities.

```python run type
reach = {   # who has this in hand, can reach that
    "agent on your laptop": ["home folder", "network", "browser"],
    "home folder": ["cloud key", "code", "photos"],
    "cloud key": ["live database", "backups", "other servers"],
    "code": ["release pipeline"], "release pipeline": ["all customers"], "browser": ["mail", "bank page"], "mail": ["reset any password"],
    "agent in a box": ["work folder"], "work folder": [],
}

def radius(start):
    seen, todo = {}, [(start, 0)]
    while todo:
        x, d = todo.pop(0)
        if x in seen: continue
        seen[x] = d; todo += [(y, d + 1) for y in reach.get(x, [])]
    return {k: v for k, v in seen.items() if v}

for start in ["agent on your laptop", "agent in a box"]:
    r = radius(start)
    print(f"{start}: {len(r)} things"); print("  ", ", ".join(f"{k} ({v})" for k, v in r.items()))
```

From the laptop, it is four steps to all customers. From the box, there is one folder.

```sketch w=600 h=220 alt="Left, circles that grow: laptop, keys, cloud, all customers. Right, a small box with a single folder inside."
[[210,190,'mut'],[150,136,'mut'],[92,84,'own']].forEach(([w,h,c])=>shape('ellipse',[130,112,w,h],{c})); text(130,117,'agent',{size:17,anchor:'middle'}); text(130,64,'keys',{size:15,c:'own',anchor:'middle'}); text(130,38,'cloud',{size:15,c:'mut',anchor:'middle'}); text(244,196,'all customers',{size:16,c:'mut'}); box(400,60,150,100,'',{c:'ok',sw:4}); text(475,104,'agent',{size:18,anchor:'middle'}); text(475,130,'one folder',{size:15.5,c:'own',anchor:'middle'}); text(475,190,'nothing more',{size:17,c:'ok',anchor:'middle'})
```

## Four ways to make it smaller

1. **Less reach**: its own room without your things. ([Sandbox](@what-sandbox))
2. **Less time**: keys that are worthless after 15 minutes. Rooms that are thrown away after the task.
3. **Less volume**: at most 5 refunds, 100 records, 2 dollars. Even a permitted thing gets a limit.
4. **A way back**: bin instead of deletion, versions, backups to which the agent has **no** access.

::: hand Volume and time
An agent may read customer records, 1,000 per minute. A theft is noticed after 6 hours. How many are gone? And with a limit of 200 per hour and an alarm at 150?
---
1,000 × 360 = **360,000 records**. With the limit at most 200 in the first hour, and the alarm comes within this hour. The limit has made the damage about **1,800 times smaller**, without knowing anything about the attack.
:::

## How large may the hole be?

For each agent, write down one sentence: "In the worst case, this agent can ... , and we accept this, because ... ." If nobody wants to sign the sentence, the agent has too many rights. If everybody can sign it, you need far fewer questions and confirmations in daily work.

::: predict What is safer: an agent that asks a person before each of 80 steps, or one that may do anything in a closed box?
---
Mostly the second. Around step 20, the person no longer reads. ([Approvals](@approvals)) The box pays attention at step 80 as well as at step 1. Best is the box, plus **one** question at the door, when something is to go out.
:::

::: exercise Your sentence
Write the sentence for an agent that writes answers to customer mails as drafts.
---
For example: "In the worst case, it writes a wrong or rude draft, and it can read the mails of **this** customer. We accept this, because a person reads each draft and because it cannot reach other customers' data." Check: is the second half technically true, or only intended? If it uses an account that sees all customers, the sentence is false.
:::

::: quiz How do you determine the blast radius?
- [ ] You count the errors of the last month
- [x] You assume that the agent is malicious and list everything it could reach
- [ ] You ask the model what it intends to do
---
Possibilities count, not intentions.
:::

::: recap
- Assume the worst case and follow every key onwards.
- Reach, time, volume, way back: four levers.
- Limits also for permitted things.
- One sentence per agent that somebody signs.
:::
