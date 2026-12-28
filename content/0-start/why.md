---
title: Why learn the part around the model
lead: Two teams use the same model. One has a product people trust. The other has a demo that breaks. The difference is what they built around it.
---
## One box among many

When people say "AI", they usually mean the **model**: a very large file of numbers that turns text into more text. You can rent one for a few rupees. So can everybody else.

A product needs much more. Something has to decide what the model gets to read, check what comes back, stop it from doing harm, keep the bill small, and carry on when a server dies at night.

```sketch w=600 h=300 alt="A small purple box, the model, in the middle. Around it: context, tools, checks, memory, sandbox, evaluation, cost and speed, deployment."
box(240,118,120,62,'model',{c:'heap',fill:'heap',tc:'ink',size:22});
[['what it reads',16,20,'own'],['tools',240,14,'ref'],['checks',440,20,'ok'],['memory',10,122,'own'],['sandbox',450,122,'ok'],['tests',16,228,'ok'],['cost and speed',216,236,'own'],['deployment',440,228,'ref']].forEach(([t,x,y,c])=>{box(x,y,t.length>10?166:134,50,t,{c,tc:'ink',size:19})});
```

Everything outside the purple box is ordinary engineering. It can be learned step by step, and it stays useful when the model is replaced. Models are replaced often: one of Google's models was released on 13 August 2026 and marked as outdated on 8 October, eight weeks later. ([Google's changelog](https://ai.google.dev/gemini/docs/changelog)) [[documented]]

## How much does the outside matter?

LangChain, a company that makes tools for agents, changed only the code around one fixed model and measured again. On the same test, the score went from 52.8% to 66.5%. ([LangChain, February 2026](https://langchain.com/blog/improving-deep-agents-with-harness-engineering)) [[reported]]

A careful study in November 2026 found the opposite for two well-made programs around the same model: almost no difference in results, but costs that differed three to four times. ([Paper](https://arxiv.org/pdf/2610.04433)) [[documented]]

Both can be true. A poor surrounding wastes a good model. A good one gets you to what the model can do, and from there on it decides the **price**, the **speed** and the **safety**. This course teaches you to measure which of the two you have.

::: predict A new, better model comes out next month. Which of your work can you keep: the prompts, the tests, the sandbox, the checks before a payment?
---
The tests, the sandbox and the checks stay. They do not depend on the model. The prompts may need changes, and some workarounds can even be deleted, because the new model no longer needs them. You can only know **which** ones if you have the tests. That is why tests come early in this course.
:::

## What you will be able to do

- Say what happens between a question and its answer, and why it takes 2 seconds and not 20.
- Work out with a pencil how much memory a model needs, what it costs, and whether to rent or to run it yourself.
- Decide whether a task needs an agent at all, and choose one of eleven patterns on purpose.
- Build the harness: context, tools, permissions, checks, recovery.
- Build a sandbox from the operating system up, and say what it does **not** protect.
- Take a system from a laptop to production, with a way back.
- Explain sovereign AI layer by layer, for India and elsewhere, without slogans.

::: quiz Why does this course spend most of its time outside the model?
- [ ] Models are not important
- [x] Anyone can rent the same model, so the difference is in what you build around it
- [ ] Models are too difficult to understand
---
We do look inside, in part 1 and part 2, as far as an engineer needs it: to predict speed, memory, cost and typical mistakes.
:::

::: recap
- A model turns text into text. A system makes that useful, safe and affordable.
- The part around the model is ordinary engineering, and it outlives the model.
- Whether a change around the model helps is a question for a measurement, not for an opinion.
:::
