---
title: "Design 1: a support assistant"
lead: The most common AI product there is. We design it completely, with numbers, and see why the best version uses the model less than you would think.
---
## The task

Kaveri Books gets 3,000 messages a day by chat. Four people answer them. The owner wants shorter waiting times, not fewer people.

**The seven questions**, in short:

1. A customer in the chat, often in the evening, has a question about an order or a rule.
2. A wrong delivery day is annoying. A wrong refund costs money. Somebody else's order is a data leak.
3. 3,000 a day, 600 in the busiest hour, that is one every six seconds. First words within 2 seconds. At most 1 rupee per message on average.
4. Orders (live, only the customer's own), rules (40 pages), nothing else.
5. The shape: see below.
6. 60 tasks from last month's real messages, 15 of them that must go to a person.
7. Owner: Meera. Every answer has a trace and a button "talk to a person".

## First count the questions

Before drawing, somebody read 200 real messages and sorted them:

| Kind | Share | What it needs |
|---|---|---|
| Where is my order? | 46% | A lookup, no thinking |
| Rules: returns, shipping, payment | 27% | The right page |
| Change or cancel | 14% | An action, with a check |
| Complaint, special case | 13% | A person, well prepared |

These numbers are invented for the exercise. Yours will be different, and this one hour of reading will change your design more than any choice of model.

## The design

```sketch w=600 h=330 alt="A message goes to a small model that names the kind. Order questions go to a template, rules to a search and a model, changes to a proposal with a check, complaints to a person with a summary."
box(8,130,96,50,'message',{c:'soft',tc:'ink',size:18}); arrow([108,155],[138,155]); box(142,122,108,66,'what kind?\nsmall model',{c:'heap',fill:'heap',tc:'ink',size:16});
[['look up + template',20,'ref'],['search + model + check',100,'heap'],['proposal, code decides',180,'ok'],['person + summary',260,'own']].forEach(([t,y,c],i)=>{box(330,y,200,50,t,{c,fill:c,tc:'ink',size:17}); arrow([254,140+i*10],[326,y+25])}); text(540,50,'46%',{size:17,c:'soft'}); text(540,130,'27%',{size:17,c:'soft'}); text(540,210,'14%',{size:17,c:'soft'}); text(540,290,'13%',{size:17,c:'soft'})
```

It is a [router](@routing), not an agent. Nobody needs a loop here.

**Path 1, orders.** The code reads the order from the database and fills a fixed sentence. No model writes anything, so nothing can be invented.

**Path 2, rules.** [Search](@rag), a middle-sized model, and a check: every number in the answer must appear in the piece it cites.

**Path 3, changes.** The model turns the sentence into a [form](@structured-output): `{"action": "cancel", "order": 1723}`. Then ordinary code decides: Does the order belong to this customer? Has it already been shipped? The customer sees exactly what will happen and presses a button.

**Path 4, person.** The model writes a summary for the colleague. That saves two minutes per case, and nobody is annoyed by a machine.

## The check in path 2, as code

```python run type
import re

def numbers(text):
    return set(re.findall(r"\d+(?:[.,]\d+)?", text))

def supported(answer, piece):
    invented = numbers(answer) - numbers(piece)
    return "send" if not invented else f"to a person, not in the source: {sorted(invented)}"

piece = "Returns are free within 30 days. After that we charge 80 rupees."
print(supported("You can return it for free within 30 days.", piece))
print(supported("You have 45 days, after that it costs 80 rupees.", piece))
```

A small and stupid check. It catches the most expensive kind of invention, and it never gets tired.

## The bill

::: hand Cost per message
Sorting (all): 400 tokens in, 5 out, small model at 0.10 / 0.50 dollars per million. Path 2 (27%): 2,500 in, 200 out, middle model at 2.00 / 10.00, no cache. Path 4 (13%): 1,500 in, 150 out, middle model. Average cost per message in dollars, and per day?
---
Sorting: 0.00004 + 0.0000025 ≈ 0.00004. Path 2: (2,500 × 2 + 200 × 10) / 1,000,000 = 0.0070, × 0.27 = 0.00189. Path 4: (3,000 + 1,500) / 1,000,000 = 0.0045, × 0.13 = 0.00059. Together ≈ **0.0025 dollars**, that is about a fifth of a rupee. × 3,000 = **7.60 dollars a day**.
:::

```python run
sort = (400 * 0.10 + 5 * 0.50) / 1e6
rules = (2500 * 2 + 200 * 10) / 1e6
person = (1500 * 2 + 150 * 10) / 1e6
average = sort + 0.27 * rules + 0.13 * person
print(f"{average:.5f} dollars per message, {average * 3000:.2f} per day")
everything_large = (6000 * 2 + 300 * 10) / 1e6
print(f"one big prompt for everything: {everything_large * 3000:.2f} per day")
```

## What was left out on purpose

- No agent. The steps are known.
- No long-term memory. The order database already knows everything that matters.
- No answers without a source, even if they would often be right.

::: predict After four weeks, 8% of the messages in path 1 are followed by "that is not what I asked". What do you do first?
---
Read twenty of them. Probably the sorting is wrong for a certain kind of sentence ("Where is my order **confirmation**?"). Add these sentences to the [test](@evals), see them fail, and then improve the sorting. Not the other way round.
:::

::: exercise A new wish
The owner now wants the assistant to give discounts to unhappy customers "when it makes sense". Design this with as little risk as possible.
---
The model may only **suggest** one of three fixed discounts, with a reason. Code checks: once per customer and quarter, not above a sum per day, not for a customer who asked for a discount in the text. Above the smallest level, a person confirms. And after two weeks, somebody looks at who got discounts. Customers learn quickly which words work.
:::

::: quiz Why does path 1 use a fixed sentence instead of a model?
- [ ] Models cannot read dates
- [x] The answer comes from the database, and a model could only make it wrong
- [ ] It sounds friendlier
---
If ordinary code can give the complete answer, use ordinary code.
:::

::: recap
- Read real messages before you draw.
- Sort first, then a separate simple path for each kind.
- The model proposes changes, and code and the customer decide.
- Nearly half of the messages need no writing model at all.
:::
