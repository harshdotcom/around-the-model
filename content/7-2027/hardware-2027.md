---
title: Hardware and prices in 2027
lead: "Memory is getting more expensive, tokens are getting cheaper, and your bill is rising anyway. These three sentences fit together."
---
## What is known

- **NVIDIA Vera Rubin** has been shipping since autumn 2026. In the quarter to October, NVIDIA sold data-centre products for 107.6 billion dollars. ([NVIDIA](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)) [[documented]]
- **What comes after it** is disputed: analysts report a delay of the next large rack to 2028; NVIDIA says the plan is unchanged. ([DCD](https://www.datacenterdynamics.com/en/news/nvidia-pushes-kyber-release-to-2028-following-manufacturing-concerns-report/)) [[reported]]
- **AMD** has announced its MI500 for 2027. ([Report](https://analyticsindiamag.com/ai-news/amd-expands-roadmap-through-2030-helios-in-full-production/)) [[forecast]]
- **Google** now builds separate chips for training and for operation, and also sells them to other data centres. ([Futurum](https://futurumgroup.com/insights/google-adds-tpu-8tx-and-8i-max-as-tpu-customers-approach-100/)) [[reported]]
- **Memory**: the market researcher TrendForce expects the fast memory (HBM) in 2027 to cost on average **121% more**. ([TrendForce](https://www.trendforce.com/presscenter/news/20260929-13255.html)) [[forecast]]

## Cheaper and dearer at the same time

- The price of a **fixed quality** has fallen by a factor of about **13 per year** since 2023, according to Epoch. Right after a quality has first been reached it falls fastest, later by about 5 per year. ([Epoch](https://epoch.ai/publications/the-plunging-price-of-thought)) [[documented]]
- Using the **best** model of the time has become **dearer**: 3 to 18 times per year for running a set of tests, because the models think longer. ([Paper](https://arxiv.org/html/2511.23455v2)) [[documented]]

```sketch w=600 h=190 alt="Two lines from the same point: the price for the same quality falls, the price for the best model rises."
arrow([50,160],[580,160],{c:'soft'}); arrow([50,160],[50,14],{c:'soft'}); shape('path',['M60 90 C200 120 340 146 560 152'],{c:'ok',sw:3}); shape('path',['M60 90 C220 84 400 60 560 24'],{c:'mut',sw:3}); text(330,128,'the same quality as today',{size:17,c:'ok'}); text(330,38,'the best of the time',{size:17,c:'mut',anchor:'end'}); text(570,182,'time',{size:16,c:'soft',anchor:'end'}); text(60,26,'price',{size:16,c:'soft'})
```

```python run type
tasks = 50_000                                             # per month
def bill(price_per_million, tokens): return tasks * tokens * price_per_million / 1e6
today = bill(3.0, 20_000)
same = bill(3.0 / 5, 20_000)
more = bill(3.0 / 5, 20_000 * 8)
best = bill(3.0 * 1.2, 20_000 * 8)
print(f"today                                       {today:>8,.0f} dollars a month")
print(f"in a year, same work at a fifth of the price{same:>8,.0f}")
print(f"... but the agent does 8 times as many steps{more:>8,.0f}")
print(f"... and you always take the newest model    {best:>8,.0f}")
```

All factors are examples. The pattern is what counts: **the price per token falls, the number of tokens rises faster.** So never plan with the price per token alone, but with the [cost per finished task](@agent-cost).

## What to do with it

1. **Rent by the month, do not buy for five years**, if you can. Neither prices nor chips are calm.
2. **Memory is the bottleneck.** So everything that saves memory saves money: [smaller number formats](@quantisation), [shared beginnings](@caching), [smaller models](@small-models).
3. **Keep the software portable.** A [model server](@model-server) that runs on chips of several makers is worth more than the last 10% of speed.
4. **Repeat the choice of model every quarter.** Today's medium class replaces last year's top class at a fraction of the price.

## Electricity

Data centres used 485 TWh in 2025, 17% more than the year before. For 2030, the International Energy Agency expects about 950 TWh, around 3% of world consumption. ([IEA](https://iea.org/reports/key-questions-on-energy-and-ai/executive-summary)) [[documented]] [[forecast]] At the same time, the energy per task has fallen by at least a factor of ten per year. It is the same pattern as with the price.

::: hand What is 485 TWh?
A household uses 1,200 kWh a year. How many households is that?
---
485 TWh = 485 × 10⁹ kWh. Divided by 1,200 = **about 400 million households**. (Data centres as a whole, not only AI.)
:::

::: predict The price of memory really does rise by 121% in 2027. Who feels it first?
---
Whoever buys now: own servers, own graphics cards. With rented models it arrives later and more weakly, because memory is only one part of the cost and the competition is strong. Long contexts and many simultaneous users could become dearer, since they need the most memory. But this is a chain of assumptions, so observe your own bill.
:::

::: exercise A plan with two prices
Calculate your AI budget for 2027 twice: once with a falling price and the same number of steps, once with a falling price and ten times as many steps. How far apart are they?
---
Often by a factor of 5 to 10. So a budget needs not one number but an **upper limit** with an alarm, and somebody who decides what happens when it is reached.
:::

::: quiz Why does the bill rise although tokens become cheaper?
- [ ] Because the providers calculate wrongly
- [x] Because agents use far more tokens per task and people switch to stronger models
- [ ] Because electricity is becoming dearer
---
Watch the cost per finished task.
:::

::: recap
- The same quality: about 13 times cheaper per year so far.
- The best of the time: dearer.
- Memory is the bottleneck of 2027.
- Rent short, keep portable, choose anew each quarter.
:::
