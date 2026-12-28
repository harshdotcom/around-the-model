---
title: Rent by the token or run your own?
lead: Everybody has an opinion. You will have a sum. It has a surprise: the most important number is how busy your machine is at three in the morning.
---
## Two kinds of bill

- **By the token**: no work, no bill. The price per token stays the same.
- **By the hour**: the machine costs the same whether it works or sleeps. The price per token depends on **you**.

```sketch w=600 h=220 alt="Two lines: the bill by the token rises with the requests, the bill by the hour is flat. They cross at the break-even point."
arrow([50,180],[570,180],{c:'soft'}); arrow([50,180],[50,16],{c:'soft'}); line(50,178,540,30,{c:'heap',sw:3}); line(50,96,540,96,{c:'ref',sw:3}); dot(322,96,'mut',14); text(420,52,'by the token',{size:18,c:'heap',anchor:'end'}); text(440,120,'by the hour',{size:18,c:'ref'}); text(306,86,'break-even',{size:17,c:'mut',anchor:'end'}); text(400,204,'requests per day',{size:17,c:'soft'}); text(58,28,'cost',{size:17,c:'soft'})
```

::: hand Find the crossing
By the token: 3,000 in and 400 out, at 0.50 and 2.00 dollars per million, no cache. Own: two cards at 4 dollars per hour each, all month, and 3,000 dollars a month for a share of a person who looks after them. From how many requests per day is your own cheaper?
---
One request: (3,000 × 0.5 + 400 × 2) / 1,000,000 = 0.0023 dollars. Own: 2 × 4 × 720 + 3,000 = 8,760 a month = 292 a day. 292 / 0.0023 = **about 127,000 requests per day**.
:::

```python run type
def by_token(requests, tin=3000, tout=400, pin=0.50, pout=2.00):
    return requests * (tin * pin + tout * pout) / 1e6

def own(cards=2, per_hour=4.0, people=3000):
    return (cards * per_hour * 720 + people) / 30

print(f"own: {own():.0f} dollars a day, busy or not")
for requests in [2_000, 20_000, 127_000, 400_000]:
    rent = by_token(requests)
    print(f"{requests:>8,} requests: by the token {rent:>7.2f} -> {'token' if rent < own() else 'own'} is cheaper")

need = 127_000 * 400 / 86_400
print(f"break-even needs {need:.0f} written tokens per second, day and night")
```

The last line is the check people forget: **can** the two cards deliver that at all? 590 per second on average, and several times as much at the peak. If not, you need more cards, and the crossing moves further away.

## Why providers are hard to beat

They serve thousands of customers in all time zones, so their cards are never idle. A comparison by the marketplace OpenRouter from November 2026 found: a large open model on four rented H200 cards was **never** cheaper than the cheapest offer by the token, and reached the average offer only at 82% load. A small model on one rented consumer card needed only 6 to 12%. ([OpenRouter](https://openrouter.ai/blog/insights/self-hosted-llm-vs-api/)) [[reported]] It sells access by the token, so it has an interest. But the pattern agrees with the sum.

::: idea The pattern
**Small model, steady load**: own is often cheaper. **Large model, load in waves**: by the token is nearly always cheaper.
:::

A scientific comparison found break-even times between a few months and several years for bought hardware. It left out staff, cooling and network, and assumed a full load. ([Paper](https://arxiv.org/html/2509.18101v3)) [[documented]] So take such times as a lower limit.

## Reasons that are not about money

- The data must not leave the house or the country. ([Sovereignty](@what-sovereign))
- It has to work without the internet: ship, mine, factory.
- You need a **changed** model or a frozen version that nobody can switch off.
- The answer must come very quickly, right next to the machine.

If one of these applies, do not ask "is it cheaper?". Ask "what does this requirement cost us, and is it worth it?" That is an honest question for the management.

::: predict A colleague says: "The card costs 30,000 dollars once, and then the AI is free." What is missing?
---
The computer around it, electricity and cooling, the space, somebody who updates it at night, the second card for failure, and the loss of value: in three years there will be chips that do the same for a fraction. And the opportunity: today's hosted model will be replaced next year for free, your card will not.
:::

::: exercise A middle way
Load during the day: 200 requests per minute. At night: 5. Data may be processed in a contracted cloud. What do you suggest?
---
By the token, or: cards rented by the hour that are switched off at night (about 12 of 24 hours halve the bill). Or a small own base for the steady part and by the token for the peaks. Before any of it: prefix cache and shorter answers, which reduce every variant.
:::

::: quiz Your own server is used at 10%. By the token, the model costs 1 dollar per million. At full load, your server would cost 0.30 per million. What does it really cost?
- [ ] 0.30
- [ ] 1.00
- [x] 3.00
---
0.30 / 0.10. The empty hours are paid for, too.
:::

::: recap
- By the token follows the load, by the hour does not.
- Compute the crossing, and check whether the machine can deliver that load at all.
- Small and steady speaks for your own, large and in waves for the token.
- Other reasons than money are legitimate, but have a price. Name it.
:::
