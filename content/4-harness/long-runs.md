---
title: Working for hours
lead: A task takes eight hours, and the desk is full after one. How do you hand over work to somebody who has forgotten everything? Hospitals know the answer.
---
## Shift work

Imagine a building site where every worker stays one hour and then forgets everything. What do you need so that the house still gets built?

- a **plan** on the wall with every single task and whether it has been checked,
- a **diary**: what was done last, what is open,
- a **clean site** at each change of shift,
- a **switch-on routine**: how do I find out in two minutes where we are?

This is exactly how Anthropic described it for its programming agents in November 2025. A first session prepares: a start script, a list of more than 200 features, all marked "does not work yet", and a progress file. Every further session takes **one** feature, tests it like a user, saves and writes the diary. ([Effective harnesses](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)) [[reported]]

```sketch w=600 h=180 alt="Three sessions one after the other. Between them lie the plan, the diary and the saved work. Each session starts by reading and ends by writing."
[0,1,2].forEach(i=>{box(20+i*200,20,160,54,'session '+(i+1)+'\none task',{c:'heap',fill:'heap',tc:'ink',size:17}); arrow([60+i*200,108],[60+i*200,78],{c:'ref'}); arrow([140+i*200,78],[140+i*200,108],{c:'ok'})}); box(20,112,560,42,'plan (checked or not)  |  diary  |  saved work',{c:'own',fill:'own',tc:'ink',size:18}); text(20,174,'read at the start',{size:15.5,c:'ref'}); text(172,174,'write at the end',{size:15.5,c:'ok'})
```

## The plan as a file

```python run type toy
import json, pathlib

PLAN, DIARY = pathlib.Path("plan.json"), pathlib.Path("diary.md")

def prepare(tasks):
    PLAN.write_text(json.dumps([{"task": t, "checked": False, "tries": 0} for t in tasks], indent=1)); DIARY.write_text("# Diary\n")

def session(n, work, check):
    plan = json.loads(PLAN.read_text())                               # 1. find out where we are
    broken = [p["task"] for p in plan if p["checked"] and not check(p["task"])]
    if broken:                                                        # 2. first repair what used to work
        todo = next(p for p in plan if p["task"] == broken[0]); todo["checked"] = False
    else:
        todo = next((p for p in plan if not p["checked"] and p["tries"] < 3), None)
    if not todo: return "finished"
    todo["tries"] += 1
    work(todo["task"])                                                # 3. exactly ONE task
    todo["checked"] = check(todo["task"])                             # 4. only the check may set this
    PLAN.write_text(json.dumps(plan, indent=1))
    with DIARY.open("a") as f: f.write(f"- session {n}: {todo['task']}: {'ok' if todo['checked'] else 'not yet, try ' + str(todo['tries'])}\n")

site, attempts = {"start page": 0, "search": 0, "basket": 0}, []
def work(task):
    attempts.append(task)
    site[task] = 1 if not (task == "search" and attempts.count("search") == 1) else 0     # search fails the first time
    if task == "basket" and attempts.count("basket") == 1: site["start page"] = 0           # and the basket breaks the start page

prepare(site)
for n in range(1, 12):
    if session(n, work, lambda t: site[t] == 1) == "finished": print("finished after", n - 1, "sessions"); break
print(DIARY.read_text())
```

Session 4 broke something old. Session 5 noticed it, because it first **checked whether everything still works**. Without this step, you find it on the last day.

## Four classic failures

| What happens | What helps |
|---|---|
| It wants to do everything at once and stops in the middle | One task per session |
| It looks around, sees much finished and says "done" | A list on which it says "not checked" |
| It leaves chaos behind | End of session: everything saved, tests green, diary written |
| It needs an hour to find out how to start the program | Start script, written in the first session |

::: predict Why is the list in JSON and why may the agent change only the field `checked`?
---
With free text, models like to rephrase, combine or delete points "for clarity". A fixed form with one allowed field prevents that. Here, not even the agent sets it, but the check.
:::

## How long is long?

One session with a good harness can now run for hours. Newer models need fewer crutches: Anthropic removed the forced new start of the context with one model generation and the division into small stages with the next. ([Harness design](https://www.anthropic.com/engineering/harness-design-long-running-apps), March 2026) [[reported]] Notice **which** parts remain: plan, check and diary. ([Throwing away](@prune))

In the same report: the same task, a small game program, cost 9 dollars and 20 minutes with a bare agent, and 200 dollars and 6 hours with the full harness. The cheap version did not really work. Whether 200 is worth it depends on what you need.

::: exercise Plan a night
"Move 340 old help pages into the new system." What do your plan, check and diary look like?
---
Plan: 340 lines with page, state, tries. Prepare: a script that converts one page and one that compares old and new (headings, pictures, links, number of words ±5%). Per session 10 pages, not one, since they are small and similar. Check: the comparison. Diary: only peculiarities ("tables with merged cells need rule 7"). After 3 failures: put it on the pile for people. In the morning a report: 322 done, 18 need you, with the reason.
:::

::: quiz What should a session do first?
- [ ] Take the next task
- [x] Read plan and diary, and check whether what is finished still works
- [ ] Tidy up the code
---
Building on something broken costs more than two minutes of looking.
:::

::: recap
- Plan, diary, clean site, switch-on routine.
- One task per session. Only the check ticks it off.
- First test the old things, then build new ones.
- Points that fail three times go to people.
:::
