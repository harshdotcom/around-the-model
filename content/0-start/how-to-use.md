---
title: How to use this course
lead: Seven parts, small steps, and always the same rhythm: meet a problem, guess, type it, change one thing, say why.
---
## The path

```sketch w=600 h=300 alt="Seven steps rising from left to right: design, serve, agents, harness, sandbox, sovereign, 2027."
[['1 System\ndesign','ref',222],['2 Run a\nmodel','heap',190],['3\nAgents','heap',158],['4 Har-\nness','ref',126],['5 Sand-\nboxes','ok',94],['6 Sove-\nreign','own',62],['7 Year\n2027','soft',30]].forEach(([t,c,y],i)=>box(6+i*85,y,80,62,t,{c,fill:c,tc:'ink',size:16.5})); text(10,18,'each part uses only what came before it',{size:18,c:'soft'})
```

If you have little time, take one of these shorter paths first:

| Your question | Lessons |
|---|---|
| When do I need an agent, and how do I build one? | [Agent or not](@agent-or-not), [the loop](@agent-loop), [tools](@tools), [stopping](@stopping), [pattern map](@pattern-map), [what a harness is](@what-harness) |
| Why does sandboxing matter? | [Agent risks](@agent-risks), [incidents](@incidents), [what a sandbox is](@what-sandbox), [the kernel line](@kernel-line), [the way out](@egress), [what it does not solve](@not-solved) |
| How is deploying an agent different? | [The flow](@flow-map), [rollout](@rollout), [durable work](@durable), [deploying agents](@agent-deploy) |
| Should I run my own model? | [Memory](@weights-memory), [KV cache](@kv-cache), [sizing](@sizing), [rent or own](@api-or-own), [when to deploy your own](@when-deploy) |
| What is sovereign AI? | All of [part 6](@what-sovereign), after the four lessons above |

## How a lesson works

- **Predict.** Stop and guess before you open the answer. A wrong guess is the best way to remember.
- **By hand.** Pencil and paper. If you can size a server on paper, no sales page can confuse you.
- **Type it here.** Many programs have this button. You type over the faded code, and it shows the first wrong character.
- **Exercise.** A small task with a hidden solution. Try for ten minutes before you look.
- **Real case.** Something that happened, with a link to who says so.
- **Questions.** They come back on the [review page](@review) at growing gaps.

::: idea The habit that matters most
Type the code, run it, then **change one number and guess what will happen**. Ten minutes every day beats three hours on Sunday.
:::

## Toys are labelled

A real language model is too big to put on a web page, and a rented one costs money. So most programs here use a **stand-in**: a few lines that behave like a model in the one respect the lesson is about. The page always says so. What you learn from it is how the **system** behaves, never how clever a model is.

- **toy model, not a real one**: the code imitates a model with simple rules.
- **unsafe on purpose**: a program with a mistake, so that you can see it and repair it.
- **not run here**: a command that needs a graphics card, an account or a program this site's test machine did not have. Everything else was really run, and the page shows its real output.

## Facts have dates and labels

This field changes every month. When a lesson says something about a product, a price, a law or a result, it links to the source and says when. Labels tell you how sure anyone can be:

| Label | It means |
|---|---|
| [[documented]] | Published by those who made, measured or decided it: a specification, a law, a data sheet, a paper you can check |
| [[reported]] | A company about its own product, or a newspaper. Often right, not independently checked |
| [[assessed]] | A judgement by experts |
| [[forecast]] | About the future. It may be wrong |

All of it was read at the end of **December 2026**. Before you spend money because of a number on these pages, open the link and look again.

## What the colours mean

```sketch w=600 h=140 alt="Purple is the model and its tokens, blue is your own ordinary code, yellow is data, keys and money, green is a check or a wall, red is a failure or something from strangers."
[['model','heap','the model\nand its tokens'],['your code','ref','ordinary\nprograms'],['data','own','data, keys\nand money'],['check','ok','a test,\na wall'],['trouble','mut','failures and\nstrangers']].forEach(([t,c,d],i)=>{box(6+i*119,14,108,46,t,{c,fill:c,tc:'ink'}); text(6+i*119,88,d,{size:16,c:'soft'})})
```

::: recap
- Meet a problem, guess, type it, change one thing, say why.
- Stand-in models are labelled. They teach the system, not the model.
- Every fact about the world has a date, a source and a label.
:::
