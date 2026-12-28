---
title: What can go wrong when software acts
lead: "A chat program that errs says something wrong. An agent that errs does something wrong. This is the whole difference, and it changes everything."
---
## Saying and doing

You have built agents with tools. Now look at the same drawing with other eyes: through every arrow, damage can pass.

```sketch w=600 h=250 alt="An agent in the middle. On the left come in: tasks, foreign texts, packages. On the right go out: files, money, messages, network. Each arrow is a way for damage."
box(230,90,140,70,'agent',{c:'heap',fill:'heap',tc:'ink',size:22}); [['a person\'s task','own',20],['mails, web pages','mut',80],['packages, skills','mut',140],['its own notes','own',200]].forEach(([t,c,y],i)=>{box(10,y,150,38,t,{c,fill:c=='mut'?c:undefined,tc:'ink',size:16}); arrow([164,y+19],[226,104+i*14],{c:c=='mut'?'mut':'soft'})}); [['files, databases',20],['money',80],['messages',140],['network',200]].forEach(([t,y],i)=>{box(440,y,146,38,t,{c:'ref',tc:'ink',size:16}); arrow([374,104+i*14],[436,y+19])})
```

## Three ways the damage starts

1. **By mistake.** Nobody is malicious. The agent misunderstands, guesses, or is too eager. "I tidied up and deleted the old database."
2. **From outside.** A stranger places text or code where the agent reads it. ([Injection](@injection))
3. **By the person.** Somebody uses the agent for something they are not allowed to do, or has been tricked themselves.

A sandbox helps against all three, because it does not ask **why** something happens. It only limits **what** can happen.

## A map of the risks

The security organisation OWASP published a list of the ten most important risks of agents in December 2025. ([OWASP](https://genai.owasp.org/top-10-for-agentic-applications-2026/)) [[documented]] In plain words, with the place in this course:

| Risk | In plain words | Here |
|---|---|---|
| Goal hijack | A foreign text gives it a new goal | [Injection](@injection) |
| Tool misuse | Allowed tool, wrong use | [Permissions](@permissions) |
| Identity and privilege abuse | It may do more than the person who asks | [Identity](@agent-identity) |
| Supply chain | A skill, package or server is malicious | [Incidents](@incidents) |
| Unexpected code execution | Text becomes a program | [Sandbox](@what-sandbox) |
| Memory poisoning | Lies in the notes, working for ever | [Notes](@notes) |
| Insecure talk between agents | One believes the other blindly | [A2A](@a2a) |
| Cascading failures | One mistake is passed on and grows | [Orchestrator](@orchestrator) |
| Misused trust | People click "yes" without looking | [Approvals](@approvals) |
| Rogue agents | It goes on although it should not | [Stop button](@stop-button) |

## How bad? A simple calculation

Not every risk deserves the same effort. Two questions: **how often** and **how bad**. And a third, often forgotten: **can it be undone?**

```python run type
risks = [  # name, times per 10,000 runs, damage in rupees, can be undone?
    ("wrong wording in a draft", 300, 100, True),
    ("deletes a file in the work folder", 40, 2_000, True),
    ("sends a mail to the wrong person", 5, 50_000, False),
    ("deletes the customer database", 0.05, 20_000_000, False),
    ("leaks a key", 0.2, 5_000_000, False)]

print(f"{'risk':<36}{'expected':>10}{'worst case':>13}")
for name, often, bad, undo in sorted(risks, key=lambda r: -r[1] * r[2] * (0.1 if r[3] else 1)):
    expected = often * bad * (0.1 if undo else 1) / 10_000
    print(f"{name:<36}{expected:>10,.0f}{bad:>13,}")
```

The numbers are invented. The point: the rare, unforgivable things stand right at the top of the list. In a test with 100 runs, you would **never** have seen them.

::: predict Your agent has worked for three months without a mistake. A colleague suggests removing the limits now. What do you say?
---
Three months without a mistake show something about the **frequent** errors. About those that happen once in 200,000 runs, they show nothing. The limits exist precisely for these. And one attack has not to do with frequency at all: it happens when somebody wants it.
:::

## Two kinds of answers

- **Make it less likely**: better model, better prompt, checks. Good, but never zero.
- **Make it less bad**: fewer rights, sandbox, undo, limits. This works even when everything else has failed.

This part is about the second kind.

::: exercise Your agent
Take an agent that you use or plan. Draw the picture above for it: what comes in, what goes out? Mark in red what strangers can influence.
---
Often forgotten on the left: names of files, texts in pictures, comments in code, answers of tools, subject lines, calendar invitations from strangers. On the right: a search query is also something that goes out, because the address can contain data.
:::

::: quiz Which measure helps when everything else has already failed?
- [ ] A better prompt
- [ ] A better model
- [x] The agent simply does not have the right to delete the database
---
Less likely is good. Impossible is better.
:::

::: recap
- An agent acts, so its errors have consequences.
- Damage starts by mistake, from outside or by the person.
- Rare and irreversible things need walls, not only tests.
- Less likely and less bad: you need both.
:::
