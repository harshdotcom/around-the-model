---
title: What sovereignty costs
lead: "\"Our own model is cheaper, the software is free.\" Sometimes true. Usually, it is forgotten that a GPU also costs money when nobody asks it anything."
---
## The number that decides: utilisation

A rented model costs per token. Your own machine costs per **hour**, whether it works or not. So everything depends on how full it is.

```python run type
def own_per_million(gpu_hour, gpus, tokens_per_second, used):
    """Price per million output tokens, if the machine is busy for the share `used` of the time."""
    return gpu_hour * gpus / (tokens_per_second * 3600 * used) * 1e6

price_api = 0.60                      # dollars per million, an example for a medium open model rented from a provider
print("used    own machine    rented")
for used in [0.02, 0.05, 0.10, 0.25, 0.50, 0.80]:
    own = own_per_million(gpu_hour=2.5, gpus=2, tokens_per_second=6_000, used=used)
    print(f"{used:>4.0%}{own:>13.2f}{price_api:>11.2f}   {'own is cheaper' if own < price_api else ''}")
limit = 2.5 * 2 / (6_000 * 3600) * 1e6 / price_api
print(f"equal at {limit:.0%} of full use. An office that works 9 to 18 on weekdays is open for {9 * 5 / (24 * 7):.0%} of the week")
```

The numbers are examples, the shape is always the same. An office that works on weekdays from 9 to 18 can never use its machine for more than 27% of the week, and within these hours not fully either.

```sketch w=600 h=200 alt="A curve: price per token of the own machine falls with utilisation. A flat line is the rented price. Left of the crossing renting is cheaper, right of it owning."
arrow([60,160],[580,160],{c:'soft'}); arrow([60,160],[60,14],{c:'soft'}); shape('path',['M80 20 C100 110 160 134 560 146'],{c:'heap',sw:3}); line(60,120,570,120,{c:'ref',sw:3}); text(400,110,'rented',{size:18,c:'ref'}); text(96,46,'own machine',{size:18,c:'heap'}); dot(171,120,'mut',14); text(186,96,'equal',{size:17,c:'mut'}); text(566,184,'how full is the machine?',{size:16.5,c:'soft',anchor:'end'}); text(68,184,'empty',{size:15,c:'soft'})
```

## What do studies say?

- A calculation by OpenRouter, a seller of access to models (so an interested party), with prices of October 2026: a certain large open model on 4 rented H200 was **never** cheaper than the cheapest suitable provider. A smaller one on a rented older card was cheaper from **6 to 12%** use on. ([OpenRouter](https://openrouter.ai/blog/insights/self-hosted-llm-vs-api/)) [[reported]]
- A scientific paper with bought hardware found break-even times from less than a month to almost six years, depending on the size and on which rented model one compares with. **Without** staff, cooling and maintenance. ([Paper](https://arxiv.org/html/2509.18101v3), 2025) [[reported]]
- Sovereign offers cost **10 to 30%** more than global ones, estimate two McKinsey partners, without naming the method. ([WEF](https://www.weforum.org/stories/digital-trust-and-safety/ai-sovereign-resilience)) [[assessed]]

Together: **small model with steady load: own. Large model with changing load: rent.** And if law or secrecy demands it, then own operation costs something, and this difference is the **price of sovereignty**. That is quite all right. One should only know it.

## The full bill

```python run type
lakh = 1e5
def year(own_gpus, price_per_gpu_lakh, years, kw, tariff, people, salary_lakh, spare=1):
    n = own_gpus + spare
    parts = {"machines": n * price_per_gpu_lakh / years, "electricity and cooling": n * kw * 1.4 * 8760 * tariff / lakh,
             "people": people * salary_lakh, "room, network, repair": 0.12 * n * price_per_gpu_lakh}
    return parts
bill = year(own_gpus=8, price_per_gpu_lakh=30, years=4, kw=1.0, tariff=9, people=3, salary_lakh=35)
for k, v in bill.items(): print(f"{k:<26}{v:>7.1f} lakh rupees")
print(f"{'together, per year':<26}{sum(bill.values()):>7.1f} lakh rupees; the machines alone are {bill['machines'] / sum(bill.values()):.0%} of it")
```

All input values are assumptions for the example. Look at the result: the **people** cost more than the machines. In almost every calculation that a seller shows you, this line is missing.

::: hand Your minimum of people
Somebody must be reachable at all times, day and night. 24 × 7 = 168 hours. One person works 40 hours, minus holidays and illness about 34. How many people do you need for that?
---
168 / 34 = **5**, only for the telephone. With three people, you can cover office hours and an emergency service with exceptions. If you have one, you do not have operation but a hero, and heroes go on holiday.
:::

::: predict A provider of rented models halves its price next year. What happens to your machine, which has been calculated for four years?
---
It becomes a bad business from the point of view of cost, and there is nothing you can do about it. Prices for the same quality have fallen strongly year after year. So calculate with a **falling** rental price, and do not buy for more than you need for other reasons. Renting GPUs by the month or year is a compromise.
:::

::: exercise Your limit
For your own case: requests per day, tokens per answer, price of the rented model. Use the [calculator](@calculator) to find out from which number of requests own operation would be cheaper. How far are you away from it?
---
Most small and medium companies find: factor 10 to 100 away. Then the case is clear, if there is no other reason. If you are within a factor of 2, first try to **fill** the machine: move work to the night, share it with another department.
:::

::: quiz Which cost item is most often forgotten?
- [ ] The electricity
- [x] The people who operate it
- [ ] The licence of the open model
---
And after that, the spare machine.
:::

::: recap
- Rented costs per token, own costs per hour. Utilisation decides.
- Small and steady: own. Large and changing: rent.
- People cost more than machines.
- The difference is the price of sovereignty. Name it.
:::
