---
title: The whole way from laptop to production
lead: One map for everything that follows. Nine stations, and at each one a question that must be answered with yes before you go on.
---
## The map

```sketch w=600 h=352 alt="Nine stations in three rows: idea on one page, 50 tasks, build on the laptop; fixed versions, gate, staging; shadow, small share, everyone. From everyone an arrow leads back to the tasks, with new failures."
const s=[['1 one page','soft'],['2 the tasks','ok'],['3 build it','ref'],['4 pin versions','own'],['5 the gate','ok'],['6 staging','ref'],['7 shadow','heap'],['8 small share','heap'],['9 everyone','ok']];
s.forEach(([t,c],i)=>{const r=Math.floor(i/3),k=i%3; box(14+k*196,36+r*84,170,54,t,{c,fill:c,tc:'ink',size:18}); if(k<2) arrow([188+k*196,63+r*84],[206+k*196,63+r*84]); else if(r<2) arrow([490,94+r*84],[110,116+r*84],{c:'soft',bend:.02})}); shape('path',['M578 230 C604 214 604 12 540 12 L330 12'],{c:'mut',sw:2.4}); arrow([330,12],[300,32],{c:'mut'}); text(300,312,'every failure in real life becomes a new task',{size:18,c:'mut',anchor:'middle'}); text(300,340,'and there is a way back from each station',{size:18,c:'soft',anchor:'middle'})
```

| Station | Question | Lesson |
|---|---|---|
| 1 One page | Do we know who needs it, and what happens if it is wrong? | [Seven questions](@design-method) |
| 2 The tasks | Are there 30 to 50 tasks with a mark? | [Evals](@evals) |
| 3 Build it | Does the simplest version pass most of them? | Part 1 |
| 4 Pin versions | Could we rebuild exactly this in a month? | [Versions](@versions) |
| 5 The gate | Is it better than what is running now, and is it safe? | [Gate](@gate) |
| 6 Staging | Does it work with real connections and false customers? | below |
| 7 Shadow | What would it have answered to real customers? | [Rollout](@rollout) |
| 8 Small share | Do 5% of real users get along with it? | [Rollout](@rollout) |
| 9 Everyone | Do we see when it gets worse? | [Monitoring](@monitoring), [Way back](@rollback) |

For a small internal tool, stations 6 to 8 shrink to "three colleagues use it for a week". But none disappears.

## What is different from ordinary software?

| | Ordinary program | AI system |
|---|---|---|
| Same input | Same result | [Different ones](@sampling) |
| Test | Passed or failed | A share, with a wobble |
| What can change it | Your code | Code, prompt, model, documents, tools, and the **vendor** |
| Failure | An error message | A friendly wrong sentence |
| Cost | Nearly fixed | Depends on every answer |

The third line is the most dangerous one. Your system can change although **nobody in your company has changed anything**: a hosted model behind a name such as "latest" was exchanged, or a document was edited.

::: idea A release is all of it together
Code, prompt, model with version, settings, tool descriptions, state of the documents: one package with one number. If you change one of them, it is a new release and goes through the gate.
:::

## Staging: a complete practice world

Station 6 is a copy of everything with invented customers. The important rule: it has **its own keys and its own databases**. In July 2025, a coding agent deleted the live database of a company, because the development and the real world used the same one. ([Report](https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/)) [[reported]]

```python run type
import os

def connect(purpose):
    world = os.environ.get("WORLD", "unset")
    if world not in {"practice", "real"}:
        raise SystemExit("refused: say first which world this is")
    if world == "practice" and purpose == "real-db":
        return "refused: practice may not touch the real database"
    return f"connected to {purpose} as {world}"

os.environ["WORLD"] = "practice"
print(connect("practice-db"))
print(connect("real-db"))
```

Better still is if the practice world does not even **have** the key for the real one. Then no mistake in the code can help.

::: exercise Where are you?
Take a project of yours, or an app that annoys you. At which station was a question answered with "will be fine"?
---
Very often number 2 (no tasks) or number 9 (nobody notices when it gets worse). These two are connected: without tasks you cannot see any deterioration.
:::

::: quiz The vendor replaces the model behind the name you use. Is that a release of your system?
- [ ] No, we have changed nothing
- [x] Yes, and it should have gone through the gate. So use a fixed version
- [ ] Only if users complain
---
Your users cannot tell whose change it was.
:::

::: recap
- Nine stations, one question each.
- Anything that changes the behaviour is part of the release.
- The practice world has its own keys and data.
- Real failures go back to the tasks. The map is a circle.
:::
