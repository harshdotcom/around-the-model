---
title: The rules in India
lead: "There is no AI law in India. But there are four rule books that concern every AI system, and one date that you should write down: 13 May 2027."
---
> This is a learner's overview from December 2026, not legal advice. For a real decision, ask a lawyer and read the original texts.

## No law of its own

The government published **guidelines** in November 2025 and says it wants to use existing laws wherever possible. ([PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=2186639)) [[documented]] In December 2026, the responsible minister of state repeated in parliament that there is no immediate plan for a comprehensive AI law. ([News24](https://news24online.com/india/india-ai-law-no-immediate-plan-for-comprehensive-legislation-new-regulatory-framework-remains-under-discussion/965835)) [[reported]]

## 1. Personal data: DPDP

The Digital Personal Data Protection Act of 2023 got its rules on 13 November 2025. They apply in stages. ([Rules, official gazette](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf)) [[documented]]

```sketch w=600 h=170 alt="A time line: November 2025 rules published, November 2026 consent managers, 13 May 2027 the main duties."
arrow([30,80],[570,80],{c:'soft'}); [['13 Nov 2025','rules published,\nthe Board',90,'ref'],['13 Nov 2026','consent\nmanagers',290,'own'],['13 May 2027','the main duties',480,'mut']].forEach(([d,t,x,c])=>{dot(x,80,c,18); text(x,58,d,{size:18,c,anchor:'middle'}); text(x,112,t,{size:16.5,c:'soft',anchor:'middle'})})
```

From **13 May 2027**, among others:

- clear notice and consent, or another permitted reason; the right to correction and deletion;
- security measures;
- a detailed report of a data breach to the Board within **72 hours**;
- keep certain logs for at least **one year**;
- fines of up to **250 crore rupees** for missing security.

**Transfer abroad** is allowed in principle, unless the government forbids certain countries. No such list was found in December 2026. "Significant" data processors, a category that the government still has to name, get stricter duties, and certain data must then stay in India. ([Act](https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf)) [[documented]]

## 2. Security incidents: CERT-In

Since 2022: report many kinds of incident within **six hours** of noticing them, and keep logs for **180 days** within India. ([Summary by the Internet Society](https://www.internetsociety.org/wp-content/uploads/2022/06/IIB-India-CERT-In-Directions-2022.pdf)) [[reported]] For AI this probably means: even if the model runs elsewhere, the logs of your gateway and your agents need a copy in India. (That is my reading. [[assessed]])

## 3. Your industry

For banks and payments, the Reserve Bank: [payment data in India](@residency-law), and since December 2026 a voluntary **guidance on AI**: a policy approved by the board, an emergency stop that works **independently of the agent**, rights only for the purpose, a clear line between what the agent does alone and what a person approves, and exit plans. ([Text of the guidance](https://taxguru.in/rbi/rbi-issues-2026-guidance-responsible-adoption-ai-financial-sector.html)) [[documented]] You recognise it: that is [part 5](@stop-button) as an official paper. Good even if you are not a bank.

## 4. Artificial content

Since **20 February 2026**, artificially made pictures, sounds and videos have to be clearly labelled and carry a permanent mark. Platforms must react to certain orders within **3 hours**, and to certain complaints within **2 hours**. ([PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2353332&reg=48&lang=2), [law firm summary](https://www.hlc.com/en/publications/india-introduces-mandatory-labelling-for-ai-and-3hour-takedown-for-illegal-content)) [[documented]]

## From rules to code

```python run type
import datetime as dt

DEADLINES = {"CERT-In: report the incident": dt.timedelta(hours=6), "DPDP: detailed report to the Board (from 13 May 2027)": dt.timedelta(hours=72)}
KEEP = {"system logs (CERT-In)": 180, "personal data logs (DPDP, from 13 May 2027)": 365}

noticed = dt.datetime(2027, 6, 5, 23, 40)              # a Saturday night
print("noticed:", noticed.strftime("%a %d %b %H:%M"))
for what, time in DEADLINES.items(): print(f"  {(noticed + time).strftime('%a %d %b %H:%M')}  {what}")
print("may be deleted:")
for what, days in KEEP.items(): print(f"  {(noticed + dt.timedelta(days=days)).strftime('%d %b %Y')}  {what}")
print("days from 28 Dec 2026 to the main duties:", (dt.date(2027, 5, 13) - dt.date(2026, 12, 28)).days)
```

Six hours after Saturday 23:40 is Sunday morning, 5:40. So the question is not only a legal one: **who has the telephone at that time?**

::: predict A user demands: "Delete my data." Your agent wrote this data into a [note](@notes), a log, a search index and a cache. What did you have to build beforehand?
---
A list of where personal data can go, and one number per person under which it can be found everywhere. Deletion then goes through all places, except what a law tells you to keep (the logs, which are then blocked for everything else). Whoever only thinks of that in May 2027 will have a bad summer. Data that was used to **train** a model cannot be deleted at all in practice. So better do not train with it.
:::

::: exercise Five things until May
You operate a chat assistant for customers in India. What do you do in the next four months?
---
1. Map: which personal data goes where, model provider included. 2. Text for notice and consent in the languages of your customers. 3. Deletion and correction, tested once from beginning to end. 4. A breach plan with names, telephone numbers and the two deadlines, practised once. 5. Contracts with all providers: place, deletion, support in case of a breach. Then a lawyer looks over it.
:::

::: quiz From when do the main duties of the data protection rules apply?
- [ ] Since November 2025
- [ ] Since November 2026
- [x] From 13 May 2027
---
Whether the date is moved again, nobody knows. Plan with it.
:::

::: recap
- No AI law, but data protection, CERT-In, industry rules, labelling.
- 13 May 2027: main duties of the DPDP rules.
- 6 hours, 72 hours, 180 days, 1 year.
- Transfer abroad is allowed in principle, with exceptions for industries.
:::
