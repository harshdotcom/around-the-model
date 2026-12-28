---
title: The context window is a desk, not a library
lead: The model sees only what lies on its desk right now. There is a limit, everything on it costs money, and a full desk makes the work worse.
---
## What the model sees

In each call, the model sees one long list of tokens: your instructions, the conversation so far, documents, the results of tools. This is the **context**. The most it can hold, input and output together, is the **context window**.

Nothing else exists for the model. It does not remember yesterday. It does not remember your last call, unless you send it again.

```sketch w=600 h=210 alt="One long bar split into rules, tools, documents, conversation, question and room for the answer. The limit is at the right end."
const p=[['rules',70,'ref'],['tools',70,'ref'],['documents',150,'own'],['conversation',120,'soft'],['question',80,'heap'],['answer',86,'heap']]; let x=10; p.forEach(([t,w,c],i)=>{box(x,60,w,56,t,{c,fill:i==5?undefined:c,tc:'ink',size:15.5,dash:i==5}); x+=w}); line(x,40,x,140,{c:'mut',sw:3}); text(x-4,32,'the limit',{size:18,c:'mut',anchor:'end'}); text(10,160,'everything here is sent again with every call',{size:19}); text(10,188,'and paid for every time',{size:19,c:'own'})
```

At the end of 2026 the large hosted models take about **one million tokens**. That is several thick books. ([For example OpenAI's](https://developers.openai.com/api/docs/models/gpt-6.2-sol)) [[documented]]

## A conversation grows by itself

Each turn sends all earlier turns again. So the total you pay for does not grow in a line. It grows like a staircase whose steps get higher.

::: hand Ten turns
The instructions have 1,000 tokens. Each turn adds 200 tokens (question and answer together). How many input tokens does turn 1 send, how many does turn 10 send, and how many all ten together? Count only what lies on the desk at the **start** of each turn.
---
Turn 1: 1,000. Turn 10: 1,000 + 9 × 200 = **2,800**. All ten: 10 × 1,000 + 200 × (0+1+...+9) = 10,000 + 200 × 45 = **19,000**.
:::

```python run type
def sent(rules, per_turn, turns):
    return [rules + per_turn * t for t in range(turns)]

for turns in [10, 50, 200]:
    all_turns = sent(1000, 200, turns)
    print(f"{turns:>4} turns: last call {all_turns[-1]:>7,} tokens, together {sum(all_turns):>10,}")
```

From 50 turns to 200 is four times as many turns. The total is far more than four times as large. This single effect explains most surprising bills for agents.

## Bigger is not better

If a million tokens fit, why not put everything on the desk?

- **Cost.** You pay for every token in every call. Some vendors charge double for very long requests: at OpenAI, a request with more than 272,000 input tokens costs twice the input price for the **whole** request. ([Pricing](https://developers.openai.com/api/docs/pricing?lang=en), December 2026) [[documented]]
- **Time.** More to read before the first word comes out.
- **Quality.** A study with 18 models found that all of them became less reliable as the input grew. A single text that is similar to the right one, but wrong, already hurts. ([Chroma, "Context Rot"](https://trychroma.com/research/context-rot), July 2025) [[documented]]

::: idea The rule for context
Give the model the **smallest set of tokens that contains what it needs**. Not everything you have, and not less than it needs.
:::

::: predict A support assistant gets the full 300-page handbook with every question. What three things will the owner notice?
---
The bill: 300 pages are roughly 150,000 to 200,000 tokens per question. The wait before the first word. And answers that mix up similar pages, for example the return rules for two countries. The repair is to look up the right two pages first. That is [retrieval](@rag).
:::

::: exercise Make room
A window has 32,000 tokens. The rules take 1,500, tool descriptions 2,500, and you want to keep 4,000 free for the answer. How many pages of 600 tokens fit if the conversation may take up to 6,000?
---
32,000 − 1,500 − 2,500 − 4,000 − 6,000 = 18,000. 18,000 / 600 = **30 pages**. In practice you would send the best 5 and spend the rest on nothing. An empty desk is not waste.
:::

::: quiz A user returns after a week and the assistant "remembers" their name. How is that possible?
- [ ] The model learned it during the last conversation
- [x] The system stored it and put it into the context again
- [ ] The context window stays open for a week
---
Memory is something **you** build around the model. ([Kinds of memory](@memory-kinds))
:::

::: recap
- The context is everything the model sees in one call. Nothing else exists for it.
- Each turn sends the whole past again, so long conversations get expensive quickly.
- Long contexts cost money, time and quality.
- The smallest set of tokens that contains the answer wins.
:::
