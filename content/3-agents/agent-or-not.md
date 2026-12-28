---
title: Do you need an agent?
lead: Usually not. This lesson gives you a test with four questions, and the honest price you pay if you say yes.
---
## Who decides the next step?

This is the whole difference:

- **Workflow**: your **code** decides what comes next. The model fills in single steps.
- **Agent**: the **model** decides what comes next. Your code provides tools and limits.

```sketch w=600 h=210 alt="Left, a workflow: a straight line of steps drawn by a programmer. Right, an agent: a model in the middle which chooses again and again between three tools."
text(10,24,'workflow: the rails exist',{size:19,c:'ref'}); flow(10,70,[['read','heap'],['look up','ref'],['write','heap']],{gap:24,bh:50,bw:72,size:17}); line(300,20,300,196,{c:'dim',dash:true}); text(320,24,'agent: a car and a goal',{size:19,c:'heap'}); box(400,84,90,50,'model',{c:'heap',fill:'heap',tc:'ink'}); [['search',314,150],['calculate',404,150],['write',496,150]].forEach(([t,x,y],i)=>{box(x,y,84,38,t,{c:'ref',tc:'ink',size:16}); arrow([430+i*15,136],[x+42,y-3],{both:true})}); text(400,66,'chooses again and again',{size:16,c:'soft'})
```

Anthropic drew this line in 2024, and most guides follow it. ([Building effective agents](https://www.anthropic.com/research/building-effective-agents)) [[documented]]

## Four questions

Build an agent only if you can answer **all four** with yes.

1. **Are the steps unknown beforehand?** If you can draw them as a flow chart, then the flow chart is the better program.
2. **Can the result be checked?** By tests, by numbers, by a quick look. An agent that nobody can check produces work for you, not results.
3. **Can a mistake be undone or stopped?** If one wrong step does real damage, it needs a person at this step, or no agent.
4. **Is it worth the price?** Agents use many times the tokens of a chat.

```python run type
def advice(steps_unknown, checkable, undoable, worth_it):
    if not steps_unknown:
        return "fixed workflow: write the steps as code"
    if not checkable:
        return "assistant: the model suggests, a person does it"
    if not undoable:
        return "agent that prepares, a person confirms the dangerous step"
    return "agent" if worth_it else "one model call with good context"

tasks = {
    "send reminders for invoices": (False, True, True, True),
    "find why the nightly test fails": (True, True, True, True),
    "write a condolence letter": (True, False, True, True),
    "pay suppliers from e-mails": (True, True, False, True),
}
for name, answers in tasks.items():
    print(f"{name:<34}{advice(*answers)}")
```

## The price

- **Money.** Anthropic measured for its own products: agents use about 4 times as many tokens as a chat, and systems of several agents about 15 times. ([Multi-agent research](https://www.anthropic.com/engineering/multi-agent-research-system), June 2025) [[reported]]
- **Time.** Minutes instead of seconds.
- **Errors add up.** See for yourself:

::: hand The chain of small errors
Each step is right with a chance of 95%. How often is a task with 10 steps right from beginning to end? With 20?
---
0.95¹⁰ = **60%**. 0.95²⁰ = **36%**. And 95% per step sounds excellent. This is why everything in part 4 is about **noticing and repairing** errors on the way.
:::

- **Testing** is harder, because every run takes another path. ([Agent evals](@agent-evals))
- **Security** becomes a topic of its own: part 5.

::: predict "An agent that books a meeting": it reads the calendar, finds a free time, sends an invitation. Agent or workflow?
---
Workflow. Three known steps, always the same. The model is needed at most to understand "sometime next week, not too early". But "Reorganise my chaotic week so that I have two free mornings" has no fixed path: moving one thing changes the others. That can become an agent, with your "yes" before anything is moved.
:::

## The good middle

Many successful products are mostly ordinary code with a model at a few places. The authors of the "12-factor agents" found this pattern in most of the agents they saw working in real companies. ([HumanLayer](https://humanlayer.dev/blog/12-factor-agents), April 2025) [[reported]] So the question is rarely "agent: yes or no?", but "**how much** may the model decide, and at which place?"

::: exercise Look at your list
Take three tasks from your work that somebody has called "agentic". Apply the four questions. How many remain?
---
In most companies it is one in three or fewer. That is good news: the other two will be finished sooner, cheaper and more reliably.
:::

::: quiz What makes a system an agent?
- [ ] It uses a large model
- [ ] It has several prompts
- [x] The model decides which step comes next
---
A system with ten model calls in a fixed order is a workflow.
:::

::: recap
- In a workflow the code decides the next step, in an agent the model does.
- Four questions: steps unknown, checkable, undoable, worth it.
- The price: tokens, time, errors that add up, harder tests, new risks.
- Give the model as much freedom as the task needs, and no more.
:::
