---
title: What a harness is
lead: "A strong horse without a harness pulls nothing. Everything between the model and the world, the loop, the tools, the memory, the checks, the limits, is called the harness. And you can build it."
---
## One sentence

> **Agent = model + harness.**

The model is bought or downloaded. You can hardly change it. The harness is **your** part: ordinary software that decides what the model sees, what it can do, and what happens with its answers.

```sketch w=600 h=260 alt="The model in the middle. Around it six parts of the harness: context, tools, loop, checks, permissions, memory. Outside: the world."
box(236,96,130,64,'model',{c:'heap',fill:'heap',tc:'ink',size:23}); box(20,16,560,226,'',{c:'ref',dash:true}); [['context',50,36,'own','what it sees'],['tools',240,26,'ref','what it can do'],['loop',430,36,'ref','what comes next'],['memory',50,166,'own','what stays'],['checks',240,184,'ok','is it right?'],['permissions',430,166,'ok','is it allowed?']].forEach(([t,x,y,c,q])=>{box(x,y,120,34,t,{c,fill:c,tc:'ink',size:17}); text(x+60,y+50,q,{size:14.5,c:'soft',anchor:'middle'})})
```

The name became common at the beginning of 2026. The programmer Mitchell Hashimoto described the habit behind it in February: each time the agent makes a mistake, build something so that it **cannot make this mistake again**. ([The text](https://mitchellh.com/writing/my-ai-adoption-journey)) Several people are named as inventors of the term, and it does not matter. The idea does. [[documented]]

## The same model, another harness

Here is a stand-in that makes one typical mistake: it answers without looking. Watch the harness, not the model.

```python run type toy
STOCK = {"tea": 0, "coffee": 12}

def model(prompt):
    """A stand-in: guesses, unless a fact lies in front of it. Repairs if it is told what is wrong."""
    for item, n in STOCK.items():
        if f"stock of {item}: {n}" in prompt and item in prompt.split("QUESTION:")[1]:
            return f"We have {n} packs of {item}." if n else f"{item} is sold out."
    return "Yes, we have plenty of tea."

def bare(question):
    return model("QUESTION: " + question)

def with_harness(question):
    items = [i for i in STOCK if i in question]                         # context: put the facts there first
    facts = "\n".join(f"stock of {i}: {STOCK[i]}" for i in items)
    for attempt in range(3):                                            # loop with a limit
        answer = model(f"{facts}\nQUESTION: {question}")
        claims_stock = "sold out" not in answer
        if all((STOCK[i] > 0) == claims_stock for i in items):          # check: compare with the truth
            return answer
        facts += f"\nYour last answer was wrong: {answer}"
    return "I am not sure, a colleague will look."                      # honest way out

print("bare   :", bare("Is there tea?"))
print("harness:", with_harness("Is there tea?"))
```

Not one word of the model was changed.

## How much does it bring?

Honest answer: **it depends, and the studies disagree.**

- LangChain changed only the harness of its programming agent. With the same model, it rose from 52.8% to 66.5% on a public test. ([Report](https://langchain.com/blog/improving-deep-agents-with-harness-engineering), February 2026) [[reported]]
- A study of seven harnesses and ten models found differences of 5 to 9.5 points for nine models and 39 for one. **Stronger models depend less on it.** ([Harness-Bench](https://arxiv.org/html/2605.27922), October 2026) [[reported]]
- Another one compared two mature programming harnesses over 447 tasks: only 0.2 points apart in quality, but up to 3 to 4 times apart in **cost**. ([What does a harness buy?](https://arxiv.org/pdf/2610.04433), November 2026) [[reported]]

::: predict How do these results fit together?
---
From nothing to a decent harness is a big step. From a good one to another good one is small for quality, but large for money. And on **your** tasks, the picture may be quite different: nobody else's harness knows your rules, tools and checks. This is where your work pays.
:::

## Three layers of work

1. **Before**: what does it see and which tools does it have? ([Context](@context-budget), [Tools](@tool-design))
2. **During**: what may it do, and how does it continue after an error? ([Permissions](@permissions), [Recovery](@recovery))
3. **After**: is it right, and what do we learn? ([Verification](@verification), [Reading transcripts](@transcripts))

::: exercise Find the harness
You use a chat program or a programming agent. Name five things in it that are **not** the model.
---
For example: the hidden system prompt. The search in your files. The question "May I run this command?". The shortening of long conversations. The display of changes with "undo". The memory of your preferences. The limit of messages. All harness.
:::

::: quiz Your agent keeps forgetting to run the tests. What does a harness engineer do?
- [ ] Write "ALWAYS run the tests!!!" in the prompt
- [ ] Wait for a better model
- [x] Build it so that "done" is only accepted after the tests have run
---
A request can be forgotten. A gate cannot.
:::

::: recap
- Agent = model + harness.
- Each mistake becomes a change so that it cannot come back.
- The gain depends on model and task. Measure it.
- Before, during, after: context, control, checks.
:::
