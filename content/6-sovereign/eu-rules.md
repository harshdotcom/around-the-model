---
title: The rules in Europe, and why they concern you
lead: Europe has the first large AI law in the world. In 2026 it was changed and partly postponed. If you have customers there, it also applies in Pune.
---
> A learner's overview from December 2026, not legal advice.

## The idea: by risk

The AI Act does not ask "how clever is it?", but "**what is it used for?**"

```sketch w=600 h=210 alt="Four levels: forbidden, high risk with many duties, must be recognisable, and everything else free."
[['forbidden','manipulating people, social scoring','mut',250],['high risk','job applications, credit, exams, police','own',340],['must be recognisable','chat programs, artificial pictures','ref',430],['the rest','spam filter, games','ok',560]].forEach(([a,b,c,w],i)=>{box(20,12+i*48,w,42,'',{c,fill:c}); text(34,30+i*48,a,{size:16.5}); text(34,47+i*48,b,{size:14,c:'soft'})})
```

A model that sorts applications for a job is "high risk", even if it is tiny. A giant model that writes poems is not.

## The dates after the change of 2026

A change law, in force since 27 July 2026, postponed some duties. ([EU law](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng/xhtml), [European Parliament](https://www.europarl.europa.eu/news/en/press-room/20260611IPR45207/ai-act-ep-approves-simplification-measures-and-nudifier-app-ban), [overview](https://fpf.org/blog/the-ai-act-implementation-timeline-what-changes-under-the-ai-omnibus)) [[documented]]

```python run type
import datetime as dt
steps = [("2025-02-02", "forbidden practices; staff must have basic knowledge of AI"), ("2025-08-02", "duties for makers of general models"),
         ("2026-08-02", "most of the law, including most transparency duties"), ("2026-12-02", "older generators must mark their output in a machine-readable way"),
         ("2027-12-02", "high-risk systems (jobs, credit, education ...)"), ("2028-08-02", "high-risk AI inside regulated products (medical devices, machines ...)")]
today = dt.date(2026, 12, 28)
for date, what in steps:
    d = dt.date.fromisoformat(date); left = (d - today).days
    print(f"{date}  {'applies' if left <= 0 else f'in {left} days':<13}{what}")
```

If you read an older article with "August 2026" for high-risk systems: it was correct then, and is out of date now.

## When does it apply to an Indian company?

If you **offer** a system in the EU, or if its **result is used** there. An Indian company that pre-sorts applications for a firm in Berlin is concerned. The size of the company does not matter for this question, only for some reliefs. (General knowledge of the law of 2024; check the text for your case.)

## What does "high risk" demand?

Read this list. You know every point:

| Demanded | In this course |
|---|---|
| Risk management | [Blast radius](@blast-radius) |
| Good test data | [Evals](@evals) |
| Technical documentation, versions | [Versions](@versions) |
| Logs | [Observability](@observability) |
| Human oversight | [Person in the loop](@human-loop) |
| Accuracy, robustness, security | Parts 1, 4 and 5 |

Whoever builds well has done the greatest part. What is still missing is mostly **writing it down**.

## Two more European things

- **Data to the USA**: the agreement for data transfer stood at the last check (June 2026), but an appeal was pending. ([Status](https://europeanmartech.eu/blog/eu-us-data-privacy-framework-2026-status)) [[reported]] Whoever relies on it needs a plan B.
- **Changing cloud**: from **12 January 2027**, cloud providers may no longer charge EU customers fees for switching. ([Report](https://datacenterdynamics.com/en/news/cloud-switching-fees-to-be-prohibited-in-the-eu-from-january-2027)) [[reported]]

::: predict Your chat assistant answers customers in France. "High risk"? Which duty applies in any case?
---
Not high risk, as long as it does not decide on credit, jobs or similar things. But people have to be able to **recognise** that they are talking with a machine, unless it is obvious. A sentence at the beginning is enough: "I am an AI assistant of ... ." This is a good custom everywhere.
:::

::: exercise Sort them
Forbidden, high risk, recognisable or free? (a) A filter for spam. (b) A program that proposes grades for school exams. (c) A generator for product pictures. (d) An authority that calculates points for "good behaviour" and denies help on that basis.
---
(a) free. (b) high risk, education. (c) recognisable: mark artificial pictures. (d) forbidden. If in doubt between two levels, read the list in the annex of the law; it is shorter than one expects.
:::

::: quiz What does the EU law look at first?
- [ ] The number of parameters
- [x] The purpose for which the system is used
- [ ] The country in which it was trained
---
For very large general models, there are additional duties for their makers.
:::

::: recap
- Four levels by purpose: forbidden, high, recognisable, free.
- High risk postponed to 2 December 2027 or 2 August 2028.
- Also applies if the result is used in the EU.
- Those who test, log and document well have done most of it.
:::
