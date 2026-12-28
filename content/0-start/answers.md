---
title: Straight answers to the big questions
lead: Twelve questions people ask first, each answered in a few lines, with the lessons that show why. Read it now as a map, and again at the end as a test.
---
## About agents

**When do I need an agent?** When nobody can write down the steps in advance, the result can be checked, and a mistake can be undone. If you can draw the steps as a flow chart, write the flow chart as code and call the model inside it. It will be cheaper, faster and easier to repair. ([Agent or not](@agent-or-not))

**What is an agent, in one sentence?** A loop: the model proposes an action, your code checks and performs it, the result goes back to the model, until it is done or stopped. ([The loop](@agent-loop))

**Which pattern should I start with?** One model call with good context. Then a fixed chain. Then one agent with a few tools. Go to several agents only when the work splits into parts that do not need each other. ([Pattern map](@pattern-map), [One or many](@one-or-many))

**What is harness engineering?** Building and improving everything around the model: what it reads, its tools, its limits, its checks and its way back after an error. When the agent makes a mistake, you change the harness so that this mistake cannot happen again. ([What a harness is](@what-harness))

## About safety

**Why does sandboxing matter?** An agent runs actions that no person wrote and that strangers can influence through the text it reads. You cannot make sure that it never wants the wrong thing. You can make sure that the wrong thing is **impossible or harmless**. ([Agent risks](@agent-risks), [What a sandbox is](@what-sandbox))

**Is a container a sandbox?** A weak one. It shares the operating system's core with everything else on the machine. For code nobody has read, use a small virtual machine or similar. ([The isolation ladder](@isolation-ladder))

**With a good sandbox, am I safe?** No. A sandbox does not stop an agent from misusing a permission you gave it. ([What it does not solve](@not-solved))

## About deployment

**How does deploying an agent differ from deploying a normal service?** Four ways: a run lasts minutes or hours, so it must survive a restart. The same input can give a different path, so tests need many tries. The code it runs is not yours, so it needs a sandbox. And the bill depends on what it decides, so it needs a budget. ([Deploying agents](@agent-deploy))

**What is the shortest safe path to production?** Pin the versions, run the tests, let the new version work in the shadow of the old one, give it 5% of the traffic, watch, and keep the old one ready. ([The deployment flow](@flow-map))

## About models and sovereignty

**Which model should I choose?** The smallest one that passes **your own** test, under a licence you can live with, that you can still get next year. Public rankings only tell you what to put on the list. ([Choosing](@choose-model), [Which model for sovereignty](@which-model))

**When should I deploy my own model?** When a rule or a secret forces you, when you have steady load that keeps the machine busy, when you need to work without a network, or when you must change the model itself. Not because it sounds cheaper: count first. ([Rent or own](@api-or-own), [When to deploy your own](@when-deploy))

**What is sovereign AI?** Being able to decide for yourself about the AI you depend on: where it runs, who operates it, whose law applies, and whether anyone else can switch it off. It has layers and degrees. Nobody has all of it. ([Part 6](@what-sovereign))

::: recap
- You will not have proof for these answers yet. That is what the lessons are for.
- When you finish the course, come back, cover the answers with your hand, and give them yourself.
:::
