---
title: The way out
lead: "When you sign a contract, you think of the wedding. This lesson is about the divorce. Whoever can leave at any time negotiates better and sleeps better."
---
## What holds you?

Not the model. Models can be exchanged in minutes. What holds you is around it:

- **Prompts** that have been tuned to one model for a year.
- **Special functions** of one provider: its agent service, its file search, its memory.
- **Data in its format**: embeddings, fine-tuned weights that you cannot take along.
- **Habits** and accounts, contracts, approvals.

```sketch w=600 h=180 alt="A thin layer of your own between app and provider. Tests, prompts and data lie on your side. Two providers can be plugged in."
box(14,50,120,70,'app',{c:'ref',fill:'ref',tc:'ink'}); arrow([138,85],[186,85]); box(190,40,130,90,'thin layer\nof your own',{c:'ok',fill:'ok',tc:'ink',size:18}); [['provider A',20,'heap'],['open model',110,'heap']].forEach(([t,y,c],i)=>{box(430,y,150,50,t,{c,fill:i?undefined:c,dash:i==1,tc:'ink',size:18}); arrow([324,85],[426,y+25],{c:i?'dim':'ink'})}); text(14,156,'on your side: tests, prompts, documents, logs',{size:17,c:'own'})
```

## The embeddings trap

Vectors of model A and of model B do **not** fit together. If your search index with 10 million pieces comes from a provider that switches its embedding model off, you must compute everything anew. That is bearable, **if you still have the texts**. So always keep the original texts and the cutting rules.

```python run type
def moving_costs(pieces, tokens_each, price_per_million, per_second):
    return pieces * tokens_each / 1e6 * price_per_million, pieces / per_second / 3600
money, hours = moving_costs(10_000_000, 400, 0.05, 2_000)
print(f"new index: {money:,.0f} dollars and {hours:.1f} hours")

parts = {   # days to change, and can it be prepared?
    "address and key of the model": (0.1, True), "tool calls, output format": (2, True), "prompts": (10, True), "own tests run again": (2, True),
    "new search index": (1, True), "special agent service of the provider": (40, False), "fine-tuned model without weights": (30, False), "new contract, approval": (45, True)}
print(f"unprepared: {sum(d for d, _ in parts.values()):.0f} days one after the other")
print("what really holds you:", [k for k, (d, prepared) in parts.items() if not prepared])
```

The days are my estimates for an example. Do this list for your system. Then you see: most of it can be prepared. Two decisions really bind you, and you should make them **deliberately**.

## A drill twice a year

One day, one team, one question: "Provider A is gone. What do we do?"

1. Run the [tests](@evals) with the replacement. Note the difference.
2. Adapt the three worst prompts.
3. Send 1% of the real traffic there. ([Rollout](@rollout))
4. Write down how long it took and what was missing.

After the second drill, it is boring. Boring is the goal.

## In the contract

- Export of all data in an open format, within 30 days, also **after** the end.
- Notice at least 6 months before a model is switched off.
- Deletion with a written confirmation.
- Prices for the time of the change.
- Who owns fine-tuned weights, and do I get them as a file?

::: predict Should you therefore use no special functions of any provider?
---
No, that would be too expensive: then you always use only the smallest common part, and build everything yourself. Use them where they bring **much**, and write down for each what the replacement would be. A dependency that you know, whose price you know, and that you have chosen is part of sovereignty. Only the unknown one is dangerous.
:::

::: exercise The one-page plan
For your most important AI system: replacement model, date of the last drill, the two things that bind you, the first three steps if the provider stops tomorrow.
---
Hang it beside the emergency plan. If the line "date of the last drill" is empty, you do not have a plan but an intention.
:::

::: quiz What must you always keep yourself to be able to change the embedding model?
- [ ] The vectors
- [x] The original texts and the rules for cutting them
- [ ] The search queries of the users
---
Vectors can be computed again from texts, not the other way round.
:::

::: recap
- Not the model binds, but what is around it.
- Tests, prompts, texts and logs on your side.
- A thin layer, and a drill twice a year.
- Choose the binding decisions deliberately.
:::
