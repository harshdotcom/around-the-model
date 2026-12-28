---
title: The calendar of rules
lead: "Five dates in 2027 that you should know, and the work that is the same for all of them."
---
## The dates

Checked on 27 December 2026. [[documented]] Laws are moved: look again before you plan with them.

| Date | What | Who should look at it |
|---|---|---|
| **1 January 2027** | Several US states begin at once, among them Colorado (automated decisions: notice, reasons, check by a person), California (automated decisions too) and New York (makers of large models report serious incidents within 72 hours). ([CIO Dive](https://www.ciodive.com/news/5-state-ai-laws-to-watch-in-2027/886623/)) | Whoever has customers there |
| **14 January 2027** | Not a law, but a date: old tuned OpenAI models are switched off. ([OpenAI](https://developers.openai.com/api/docs/deprecations)) | Whoever still uses them |
| **13 May 2027** | **India**: the main duties of the data protection law. ([India's rules](@india-rules)) | Everyone with users in India |
| **2 August 2027** | EU: each country must have a test room (sandbox) for AI under supervision. ([Cuatrecasas](https://www.cuatrecasas.com/en/global/intellectual-property/art/digital-omnibus-ai-has-been-published)) | A chance for start-ups |
| **2 December 2027** | **EU**: duties for high-risk AI, such as in recruiting or credit. ([EU rules](@eu-rules)) | Whoever sells such systems there |

Already in force: since 2 December 2026, artificially made content must be marked in the EU, also by older systems. ([Orrick](https://www.orrick.com/en/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes))

```sketch w=600 h=130 alt="Timeline of 2027 with five dots: January, January, May, August, December."
arrow([20,60],[585,60],{c:'soft'}); [[34,'1 Jan','US states','ref'],[250,'13 May','India','mut'],[384,'2 Aug','EU sandboxes','ok'],[540,'2 Dec','EU high risk','mut']].forEach(([x,d,t,c])=>{dot(x,60,c,15); text(x<60?14:x,40,d,{size:17,c,anchor:x<60?'start':'middle'}); text(x<60?14:x,92,t,{size:16,c:'soft',anchor:x<60?'start':'middle'})}); text(300,122,'the work is the same for all of them',{size:16.5,c:'own',anchor:'middle'})
```

## The common core

If you put the laws beside each other, the same seven things come up again and again:

```python run type
from datetime import date
need = {"register of systems": "IN EU US", "tell people that AI is involved": "EU US", "explain a decision and let a person check it": "EU US",
        "report an incident in time": "IN EU US", "delete data on request": "IN EU US", "log and evidence": "IN EU", "a responsible person": "IN EU US"}
done = {"register of systems", "a responsible person", "log and evidence"}
order = sorted(need, key=lambda n: (n in done, -len(need[n].split())))
for n in order: print(f"{'done' if n in done else 'OPEN'}  {n:<46}{need[n]}")
today = date(2026, 12, 28)
for name, d in [("India", date(2027, 5, 13)), ("EU high risk", date(2027, 12, 2))]:
    print(f"{name}: {(d - today).days} days, that is {(d - today).days // 14} sprints of two weeks")
```

This assignment is simplified and is no legal advice. But the idea carries: build these seven **once**, as part of your system, not once per law. Then a new law is mostly a new column in the table.

## The gap between law and technology

Most rules were thought up for programs that **answer**. Agents **act**, over many steps, with several providers. Who is the "operator" when an agent of company A gives an order to an agent of company B? NIST in the USA has been working since February 2026 on standards for agents; a finished one does not exist yet. ([NIST](https://www.nist.gov/caisi/ai-agent-standards-initiative)) [[documented]] Until then: whatever is not in the law must be in your **contract**.

::: predict 19 weeks remain until 13 May 2027. What do you begin with, if nothing exists yet?
---
With the **list**: which systems have data about people, and which data? Without it, everything else is guesswork. Then deletion, since it changes the technology the most (logs, search index, notes, backups). Then the plan for incidents with one drill. The text for the website comes last, although most begin with it.
:::

::: exercise Make the calendar yours
Which of the dates concern you? For each: who is responsible, what is missing, what do you do by the end of January?
---
For most readers in India without foreign customers, only one remains: 13 May. That is good news. Concentrate on it, and put "check whether the date still applies" in the calendar for the first of each month.
:::

::: quiz What is the cleverest way to deal with many AI laws?
- [ ] A separate project for each law
- [x] Build the common core once, and add the differences
- [ ] Wait until they are all in force
---
Register, notice, explanation, incident, deletion, log, responsible person.
:::

::: recap
- 13 May 2027 for India, 2 December 2027 for the EU's high risk.
- Seven common building blocks. Build them once.
- Rules for agents that act are still missing. Use contracts.
- Dates move. Look again each month.
:::
