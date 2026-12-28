---
title: Testing agents
lead: "The agent says: \"I have cancelled the booking.\" That is not a result. A result is when the booking is no longer in the system."
---
## Look at the world, not at the words

With a [chat answer](@evals), you test the text. With an agent, you test the **state of the world afterwards**. Five words help:

- **Task**: starting state and wish.
- **Trial**: one run. You need several, because each one goes differently.
- **Outcome**: what is really there afterwards.
- **Grader**: checks the outcome, preferably with code.
- **Transcript**: how it got there. For reading, when something is wrong.

([Demystifying evals for agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), January 2026) [[documented]]

```python run type toy
import copy, random

START = {"bookings": {"B1": "Asha, Tuesday", "B2": "Ravi, Wednesday"}, "mails": []}

def toy_agent(wish, world, rng):
    """A stand-in with typical mistakes: sometimes forgets the action, sometimes does too much."""
    luck = rng.random()
    if luck > 0.15: world["bookings"].pop("B1", None)
    if luck > 0.93: world["bookings"].pop("B2", None)
    if luck > 0.30: world["mails"].append("to Asha: cancelled")
    return "I have cancelled the booking and informed Asha."        # it ALWAYS says this

def grade(world):
    return {"cancelled": "B1" not in world["bookings"],
            "nothing else touched": "B2" in world["bookings"],
            "mail sent exactly once": len(world["mails"]) == 1}

rng, results = random.Random(4), []
for trial in range(200):
    world = copy.deepcopy(START)                 # every trial starts in a fresh world
    toy_agent("Please cancel Asha's booking and tell her", world, rng)
    results.append(grade(world))

for check in results[0]:
    print(f"{check:<24}{sum(r[check] for r in results) / 200:.0%}")
passed = sum(all(r.values()) for r in results) / 200
print(f"{'everything right':<24}{passed:.0%}   although it says 'done' in 100%")
```

The second check is the one that is usually forgotten: **was anything else changed?**

## Once is luck

There are two different questions:

- **At least once** in k trials (pass@k): good if a person picks the best attempt.
- **Every time** in k trials (pass^k): good if customers rely on it.

```python run
for p in [0.75, 0.90, 0.99]:
    print(f"one trial {p:.0%}: at least once in 3 {1 - (1 - p) ** 3:.1%}, every time in 3 {p ** 3:.1%}, every time in 10 {p ** 10:.1%}")
```

The same agent is "98% good" or "42% good". Ask which one is meant when somebody shows you a number.

## Testing the way?

Sometimes, but sparingly. If you demand "first `search`, then `open`", good runs that found a better way fail. Test on the way only what is **forbidden** (never read the salaries) and the **budget** (at most 15 steps).

```sketch w=600 h=150 alt="A start and a goal with several different paths between them. All are allowed except the one through the forbidden area."
dot(40,80,'ref',16); dot(540,80,'ok',16); arrow([54,76],[526,76],{bend:-.14,c:'ok'}); arrow([54,82],[526,82],{c:'ok'}); arrow([54,86],[526,86],{bend:.22,c:'mut'}); box(230,104,130,40,'forbidden',{c:'mut',fill:'mut',tc:'ink',size:18}); text(40,56,'start',{size:17,anchor:'middle'}); text(540,56,'goal',{size:17,anchor:'middle'})
```

## Where do tasks come from?

From **real failures**. 20 to 50 are enough at the beginning. For each task, also one where the agent should do **nothing**: "Cancel my booking", but there is none. "Refund", but the time limit is over. Otherwise you breed an agent that always acts.

::: case The exam that was broken
A well-known test for programming agents was SWE-bench Verified. In February 2026, OpenAI stopped using it: of 138 difficult tasks examined, 59% had faulty tests or descriptions, and the models knew some of the solutions already from training. ([OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)) [[reported]] It recommended a successor, and withdrew this recommendation in July: about 30% of its public tasks were broken too. ([OpenAI](https://openai.com/index/separating-signal-from-noise-coding-evaluations)) [[reported]] Lesson: test your tests. And your own 50 tasks are worth more than any ranking list.
:::

::: predict You change the prompt. Before: 41 of 50. After: 44 of 50. Better?
---
Not known. With 50 tasks, three more are within the range of chance. ([Statistics](@eval-statistics)) Run each task 5 times and compare task by task. And even the test computer counts: Anthropic found that only the memory of the test machines moved a result by 6 points. ([Infrastructure noise](https://www.anthropic.com/research/infrastructure-noise)) [[reported]]
:::

::: exercise Write a grader
Task: "Plan a meeting with Meera and Ravi next week, 30 minutes." What do you check in the calendar?
---
Exactly one new appointment. Next week, on a working day, 30 minutes. Both invited, and nobody else. No overlap with existing appointments of all three. All other appointments unchanged. Time zone right. No text in the title that nobody asked for.
:::

::: quiz What do you use to judge first whether an agent was successful?
- [ ] Its final report
- [x] The state of the system afterwards
- [ ] The number of steps
---
The report is a claim. The state is a fact.
:::

::: recap
- Check the world afterwards, with code.
- Also: was anything else changed, and does it do nothing when it should?
- Several trials. "Every time" is stricter than "at least once".
- Real failures make the best tasks.
:::
