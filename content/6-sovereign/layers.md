---
title: The layers, from electricity to the app
lead: "\"We are independent, we use our own app.\" And below it? Go down floor by floor, and see how far your independence reaches."
---
## Five floors

The Indian government describes AI in five layers: application, model, compute, data centre and network, energy. ([PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2223115), February 2026) [[documented]] We add two that people like to forget: **data**, and **people** who can operate it.

```sketch w=600 h=280 alt="A tower of seven layers from energy at the bottom to the application at the top, with the typical degree of dependence at each."
[['application','ref','mostly own'],['people who can run it','own','the most forgotten'],['data and tests','own','should be your own'],['model','heap','open or rented'],['chips and software for them','mut','few makers in the world'],['data centre, network','ref','own country possible'],['energy','soft','grid, own backup']].forEach(([t,c,r],i)=>{box(20,12+i*37,300,33,t,{c,fill:c=='soft'?undefined:c,tc:'ink',size:17}); text(336,34+i*37,r,{size:16.5,c:c=='mut'?'mut':'soft'})})
```

Each floor stands on the one below. If one falls, everything above it falls too. But they fall at **different speeds**:

| Floor stops | You notice after |
|---|---|
| Rented model by API | Seconds |
| Electricity | Seconds, with batteries and generator hours to days |
| Data centre, network | Minutes |
| Licence for an open model that you have downloaded | Usually never for this version |
| New chips are not delivered | Months to years: what stands there goes on running |
| People leave | Weeks, and it is worst then |

This is a comforting table. **What you have already got, nobody can easily take away.** Downloaded weights and installed chips go on working. An API does not.

## Calculate your weakest floor

```python run type
layers = {   # how many independent sources? how many days can we go on without it?
    "application": (1, 9999), "people": (2, 30), "data": (1, 9999), "model": (3, 9999),
    "chips": (1, 900), "data centre": (2, 3), "energy": (2, 2)}

print(f"{'layer':<14}{'sources':>8}{'days without':>14}")
for name, (sources, days) in sorted(layers.items(), key=lambda x: (x[1][1], x[1][0])):
    note = "<- plan for this" if days < 60 and sources < 3 else ""
    print(f"{name:<14}{sources:>8}{('years' if days > 3000 else days):>14}  {note}")
```

The figures are an example of a company with its own small installation. Fill in yours. The table shows something surprising: for this company, the weak point is not the famous chips, but **two people** and the power supply.

## The chip floor

Here, almost all countries are dependent. A single company in Taiwan had about 74% of the world's turnover in contract chip making in autumn 2026. ([TrendForce, reported](https://biz.heraldcorp.com/article/10967255)) [[reported]] Europe's large programme for AI factories signed letters of intent with AMD, NVIDIA and Qualcomm, all from the USA. ([EU Commission](https://ec.europa.eu/commission/presscorner/api/files/document/print/en/ip_26_1708/IP_26_1708_EN.pdf)) [[documented]] So whoever claims "complete sovereignty" should be asked about this floor. More: [Hidden dependencies](@hidden-dependencies).

::: predict A ministry buys an Indian app that runs on Indian servers. The app calls a model by API in another country. At which floor is it sovereign?
---
At the top and in the data centre, not at the model. And since the questions are sent there, the **data** floor has fallen as well. One call is enough. So for "sovereign" offers, always ask to see the list of **all** outgoing connections. ([Egress](@egress))
:::

::: exercise Go down the floors
For an AI service you know: who provides each floor? Where do you not know the answer?
---
The floors where you write "?" are your homework. Often it is the middle: which chips, whose data centre, and which company stands behind the "own" model. Ask the provider in writing. A good one answers within a day.
:::

::: quiz Which floor, if it is stopped, hits an installation with downloaded weights **last**?
- [ ] Energy
- [ ] People
- [x] New chips
---
Those that stand in the rack go on calculating for years.
:::

::: recap
- Application, people, data, model, chips, data centre, energy.
- What you have, goes on working. What you rent, can stop at once.
- Look for the weakest floor, not the most famous one.
- Nobody is independent at the chip floor.
:::
