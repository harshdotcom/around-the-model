---
title: Who really needs it?
lead: Not everyone. For a small shop, "sovereign AI" is often an expensive answer to a question that nobody asked. Here is how to find out honestly.
---
## Four good reasons

1. **Law or contract demands it.** Payment data, state secrets, certain health data, a contract with an authority.
2. **A stop would be a catastrophe.** Hospital, power grid, emergency number.
3. **The knowledge is the business.** The formula, the drill data, the unpublished drawings.
4. **The market does not serve you.** Your language, your script, your village without a network.

And three bad ones: "The competition does it." "It sounds good." "We do not trust anyone", without being able to say what exactly one is afraid of.

```sketch w=600 h=260 alt="A square with two axes: how bad is a stop, how secret is the data. Low and low: rent. High and high: own operation. In between: mixtures."
arrow([60,220],[580,220],{c:'soft'}); arrow([60,220],[60,14],{c:'soft'}); text(570,244,'data more secret',{size:16.5,c:'soft',anchor:'end'}); text(72,24,'a stop is worse',{size:16.5,c:'soft'}); box(80,140,190,66,'rent,\nand sleep well',{c:'ref',fill:'ref',tc:'ink',size:17}); box(80,46,190,76,'two providers,\nopen model in reserve',{c:'own',fill:'own',tc:'ink',size:17}); box(330,140,230,66,'region, contract,\nblacken out names',{c:'own',fill:'own',tc:'ink',size:17}); box(330,46,230,76,'own operation',{c:'mut',fill:'mut',tc:'ink',size:18})
```

## The three questions as a program

```python run type
def advice(law_demands, stop_costs_per_day, secret, own_people, requests_per_day):
    """Rough advice. Costs in lakh rupees. secret: 0 public, 1 internal, 2 confidential, 3 must never get out"""
    if law_demands or secret == 3:
        return "own operation or a provider under your own law" + ("" if own_people >= 3 else ", but first find people: three at least")
    if stop_costs_per_day > 50:
        return "two independent ways: a rented model, and an open one that is ready"
    if secret == 2:
        return "rented in a region of your country, with a contract, names blackened out"
    if requests_per_day > 500_000 and own_people >= 3:
        return "calculate own operation, for reasons of cost"
    return "rent. Keep prompts, tests and data portable"

cases = {"shop with 200 mails a day": (False, 0.1, 1, 0, 200), "bank, payment data": (True, 500, 3, 12, 2_000_000),
         "clinic with 3 IT people": (False, 80, 2, 3, 4_000), "law firm": (False, 2, 2, 1, 900), "game with chat figures": (False, 5, 0, 6, 3_000_000)}
for name, c in cases.items(): print(f"{name:<27}{advice(*c)}")
```

The limits (50 lakh, 500,000 requests, 3 people) are **my own suggestions** for a first conversation. Argue about them. That is the purpose of the program.

## Cheap steps for everyone

Even those who rent can win much independence with little effort:

- **Own the tests.** With [your own 50 tasks](@evals), you can change the model within days.
- **Own the prompts and tool cards**, in your own version control, not in a provider's web page.
- **A thin layer** between your app and the model. ([Model gateway](@reference-design))
- **Try the replacement twice a year**: one day with another model. If that works, nobody can blackmail you.

I would call this **little sovereignty**. It costs a few days and covers most of what most companies need.

::: predict A start-up with 8 people wants to buy its own GPUs "for sovereignty". Its data is public product texts. What do you advise?
---
No. No law, no secrecy, no catastrophe if it stops for a day. The GPUs bind money and the only two people who understand them. Little sovereignty: thin layer, own tests, second provider tested. If the product is really about the model itself, then calculate again.
:::

::: exercise Your square
Put five AI uses of your company or your studies into the square. Which one belongs at the top right?
---
Often none or exactly one. This is a good result: you then build **one** thing with great care, and rent the rest calmly.
:::

::: quiz Which is a good reason for own operation?
- [ ] All the large companies do it
- [x] A contract forbids that the data is processed by foreign companies
- [ ] Open models are free
---
"Free" is only the file. ([Cost](@sov-cost))
:::

::: recap
- Law, catastrophe, core knowledge, gap in the market: four good reasons.
- Two axes: how bad is a stop, how secret is the data.
- Little sovereignty for everyone: own tests, own prompts, thin layer, practise changing.
- Do not buy GPUs out of a feeling.
:::
