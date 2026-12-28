---
title: A map of all patterns
lead: Eleven patterns have proved themselves. They answer only three different questions. Once you see that, you can combine them freely.
---
## Three questions

1. **Who decides the way?** Code, the model, or a second model.
2. **How is the work divided?** One after the other, at the same time, or by subject.
3. **Who checks?** Nobody, code, a second model, or a person.

```sketch w=600 h=356 alt="The patterns sorted from code decides at the left to the model decides at the right, and from one worker at the bottom to many at the top."
arrow([40,300],[580,300],{c:'soft'}); arrow([40,300],[40,14],{c:'soft'}); text(56,322,'code decides',{size:16,c:'soft'}); text(578,322,'the model decides',{size:16,c:'soft',anchor:'end'}); text(52,26,'many workers',{size:16,c:'soft'}); text(200,290,'one worker',{size:16,c:'soft'});
[['chain',60,226,'ref'],['router',190,188,'ref'],['parallel',60,96,'ref'],['judge loop',190,130,'ok'],['single loop',440,232,'heap'],['plan first',320,190,'heap'],['orchestrator',330,60,'heap'],['handoff',460,130,'heap'],['blackboard',470,40,'heap']].forEach(([t,x,y,c])=>box(x,y,110,38,t,{c,fill:c,tc:'ink',size:16}));
text(310,348,'possible everywhere: a person in the loop, waiting for events',{size:16,c:'own',anchor:'middle'})
```

| Pattern | In one sentence | Lesson |
|---|---|---|
| **Single loop** | One model with tools until it is done | [The loop](@agent-loop) |
| **Chain** | Fixed steps, a check between them | [Chaining](@chaining) |
| **Router** | Sort first, then the right special path | [Routing](@routing) |
| **Parallel** | Several at once: divide or vote | [Parallel](@parallel) |
| **Orchestrator and workers** | A boss divides the work while it is running | [Orchestrator](@orchestrator) |
| **Judge loop** | One writes, one criticises, again | [Evaluator loop](@evaluator-loop) |
| **Plan first** | Write the plan, carry it out, revise it | [Plan and execute](@plan-execute) |
| **Handoff** | One passes the conversation to another | [Handoff](@handoff) |
| **Blackboard** | All write on a common board | [Blackboard](@blackboard) |
| **Person in the loop** | At certain points a human decides | [Person in the loop](@human-loop) |
| **Waiting for events** | Sleeps until something happens | [Event-driven](@event-agents) |

Names differ from guide to guide. A supervisor, a coordinator and an orchestrator are mostly the same thing. ([Anthropic](https://www.anthropic.com/research/building-effective-agents), [Google Cloud](https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system), [Microsoft](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns), [OpenAI](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/)) [[documented]]

## What do they cost? A comparison

The same task, "compare three offers and recommend one", with invented but plausible sizes:

```python run type
def total(calls):
    """calls: list of (tokens read, tokens written, group). The same group runs at the same time."""
    read, write = sum(c[0] for c in calls), sum(c[1] for c in calls)
    groups = {}
    for r, w, g in calls:
        groups[g] = max(groups.get(g, 0), r / 5000 + w / 60)
    return read, write, sum(groups.values())

offer, notes = 4000, 300
patterns = {
    "one call with everything": [(3 * offer, 600, 0)],
    "chain": [(offer, notes, i) for i in range(3)] + [(3 * notes, 600, 3)],
    "parallel": [(offer, notes, 0)] * 3 + [(3 * notes, 600, 1)],
    "single loop": [(1000 + i * (offer + 100), 100, i) for i in range(4)] + [(1000 + 3 * (offer + 100), 600, 4)],
    "orchestrator": [(1000, 200, 0)] + [(offer + 1500, 500, 1)] * 3 + [(3000, 700, 2)],
}
print(f"{'':<26}{'read':>8}{'written':>9}{'seconds':>9}")
for name, calls in patterns.items():
    r, w, s = total(calls)
    print(f"{name:<26}{r:>8,}{w:>9,}{s:>9.0f}")
```

One call with everything is unbeatable **here**. It loses when the offers no longer fit on the desk, or when the model mixes them up. Always begin at the top of such a table and go down only when a test shows that you must.

::: predict Why does the single loop read the most, although it does the same work?
---
Because in every round it reads everything from the rounds before again. Offer 1 is read four times. The prefix cache makes this cheaper, but not free. A chain reads each offer once and only passes on the notes.
:::

## Combine

Real systems are mixtures: a router in front, behind it a chain for the simple cases and a single loop for the difficult ones, and a person before every payment. The [pattern finder](@patterns) helps you to choose.

::: exercise Recognise them
(a) A program asks three models whether a photo shows a rash, and takes the majority. (b) A text is written, checked and improved up to three times. (c) A support bot asks "invoice or technical?" and passes you on to another bot. Which patterns?
---
(a) Parallel, as a vote. (b) Judge loop. (c) Router if it only sorts, handoff if the second bot takes over the conversation itself.
:::

::: quiz With which pattern do you begin a new project?
- [x] With the simplest that could pass your tests, often one single call
- [ ] With an orchestrator, so that it can grow
- [ ] With the one the framework recommends
---
Growing is easy if you have tests. Removing unnecessary complexity is hard, because nobody dares to touch it.
:::

::: recap
- Three questions: who decides, how is it divided, who checks?
- Eleven patterns, mostly with several names.
- Loops read the past again and again, chains do not.
- Start simple, combine later, let the test decide.
:::
