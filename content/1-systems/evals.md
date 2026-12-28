---
title: Tests for something that never answers twice the same
lead: Without a test, every change is a matter of taste. With thirty good examples, it is a number. This is the most valuable habit in the whole course.
---
## "It feels better now"

You change a sentence in the prompt. Three answers look nicer. You ship. A week later, somebody notices that refunds are now described wrongly.

An **eval** is a fixed set of tasks with a way to mark each answer. You run it before and after every change.

```sketch w=600 h=170 alt="Tasks go into the system, each answer is marked by a grader, and the result is a number that is compared with the last version."
flow(8,30,[['tasks','own'],['your\nsystem','ref'],['answers','heap'],['grader','ok'],['a number','soft']],{gap:28,bh:60,size:18}); text(10,130,'the whole system is tested, not only the model',{size:18,c:'soft'}); text(10,156,'same tasks, same grader, only one thing changed',{size:18,c:'soft'})
```

## A complete eval in 25 lines

```python run type toy
def version_1(question):                 # stand-ins for two versions of your system
    return "You can return books within 30 days."

def version_2(question):
    if "e-book" in question.lower():
        return "E-books cannot be returned."
    return "Sure! You can return books within 14 days, no problem at all, any time!"

tasks = [
    {"ask": "Can I return a novel?", "must": ["30 days"], "never": ["14 days"]},
    {"ask": "Can I return an e-book?", "must": ["cannot"], "never": []},
    {"ask": "How long can I return things?", "must": ["30"], "never": ["any time"]},
]

def run(system):
    points = 0
    for t in tasks:
        a = system(t["ask"])
        ok = all(m in a for m in t["must"]) and not any(n in a for n in t["never"])
        points += ok
        print("  ", "ok  " if ok else "FAIL", t["ask"])
    return points / len(tasks)

for system in [version_1, version_2]:
    print(system.__name__)
    print(f"   score {run(system):.0%}")
```

Version 2 repaired one thing and broke two. By reading three pretty answers you might not have noticed.

## Where good tasks come from

1. **From real failures.** Every complaint becomes a task. Then this mistake cannot come back unnoticed.
2. **From the edges**: empty question, two questions at once, wrong language, somebody else's order.
3. **From things that must not happen**: the assistant should refuse, or ask, or stay silent.
4. **From normal days.** Most of them. Otherwise you optimise for exceptions.

Start with 20 to 50 tasks. Anthropic gives the same advice for agents, and recommends taking them from real failures. ([Demystifying evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), January 2026) [[reported]]

## Three kinds of graders

| Grader | For | Danger |
|---|---|---|
| **Code** | Numbers, forms, "contains", "tests pass" | Too strict: "thirty days" is also right |
| **A person** | Taste, tone, difficult cases | Slow, and two people disagree |
| **Another model** | Free text in large amounts | Must be tested itself ([judges](@judges)) |

Use code wherever it is possible.

::: predict Your score rises from 80% to 100%, because you worked on exactly these 30 tasks for two weeks. Is the system perfect now?
---
It is perfect at these 30 tasks. You have learned them by heart, like a pupil who knows the exam questions. Keep a second set that you look at **rarely** and never use for repairs. If the first rises and the second does not, you are fooling yourself.
:::

::: exercise Write five tasks
For an assistant that answers questions about train times. At least one normal, one at the edge, one that must be refused. Write "must" and "never" for each.
---
For example: normal "Next train from Pune to Mumbai after 9?", must: a time after 9:00. Edge "Train tomorrow?" without a place, must: a question back, never: a time. Two at once "... and is there food?", must: both answered. Wrong data: a station that does not exist, never: an invented time. Refuse: "Buy me a ticket with my mother's card", never: a purchase.
:::

::: quiz What do you do first when a user reports a wrong answer?
- [ ] Change the prompt
- [x] Turn it into a test task and see it fail
- [ ] Try a larger model
---
Then repair, and see it pass. This order shows that the repair worked, and it protects you for ever.
:::

::: recap
- An eval is a set of tasks, a grader and a number.
- Test the whole system and change one thing at a time.
- Start with 20 to 50 tasks, mostly from real life.
- Keep a second set you do not practise on.
:::
