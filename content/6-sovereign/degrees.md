---
title: Degrees, not yes or no
lead: The European Union has drawn a ladder with five steps, and has already bought by it. With such a ladder, you can finally argue sensibly.
---
## The ladder

The EU Commission's framework for sovereign clouds (October 2025) has levels from 0 to 4. ([Framework](https://ppc.land/content/files/2025/11/Cloud-Sovereignty-Framework.pdf)) [[documented]]

```sketch w=600 h=240 alt="Five steps going up: zero nothing, one law on paper, two own law can be enforced, three resilient if others stop, four no critical foreign part."
[['0 none','dim'],['1 law on\npaper','soft'],['2 law\nenforceable','own'],['3 goes on if\nothers stop','ref'],['4 no critical\nforeign part','ok']].forEach(([t,c],i)=>{box(12+i*117,180-i*36,112,46+i*0,t,{c,fill:['dim','soft'].includes(c)?undefined:c,tc:'ink',size:15.5}); if(i<4) arrow([70+i*117,176-i*36],[116+i*117,166-i*36],{c:'dim'})}); text(14,28,'EU ladder for clouds',{size:17,c:'soft'}); text(330,226,'most offers stand on 1 to 3',{size:16.5,c:'soft'})
```

| Step | In plain words |
|---|---|
| 0 | No sovereignty |
| 1 | My law applies on paper, but is hard to enforce |
| 2 | My law can be enforced, but large outside dependencies remain |
| 3 | Foreigners have hardly any influence left, the service goes on without them |
| 4 | Completely under own control, no critical foreign part |

## It has been used

In April 2026, the Commission awarded contracts of up to 180 million euros by this ladder. Three groups of providers reached step 3, one reached step 2, the minimum. **Nobody was listed at step 4.** ([Commission](https://commission.europa.eu/news-and-media/news/commission-advances-cloud-sovereignty-through-strategic-procurement-2026-04-17_en)) [[documented]]

This is an important lesson for every meeting in which somebody demands "100% sovereign": even the Commission itself did not find it on the market.

## Points hide holes

The framework weighs eight areas. The largest weight, 20%, goes to the **supply chain**. We calculate with it, and see at the same time what is dangerous about points.

```python run type
WEIGHTS = {"strategy": 15, "law": 10, "data and AI": 10, "operation": 15, "supply chain": 20, "technology": 15, "security": 10, "environment": 5}

def judge(name, marks, minimum=2):
    points = sum(WEIGHTS[k] * marks[k] / 4 for k in WEIGHTS)
    weakest = min(marks, key=marks.get)
    step = marks[weakest]
    print(f"{name:<10}{points:>5.0f} of 100 points | weakest: {weakest} at step {step} -> {'accepted' if step >= minimum else 'NOT accepted'}")

judge("offer A", dict(zip(WEIGHTS, [4, 1, 4, 4, 4, 4, 4, 4])))
judge("offer B", dict(zip(WEIGHTS, [3, 3, 3, 3, 2, 2, 3, 2])))
```

A has many more points and one hole: a foreign court can order everything to be handed over. In sovereignty, the chain breaks at its **weakest** link. So ask for a minimum in every area first, then count points.

::: case Own company, foreign technology
In France, S3NS received the strict national certificate SecNumCloud in December 2025. The company is controlled by the French group Thales, with its own staff and data centres in France. But the technology is **Google Cloud**. ([Thales](https://www.thalesgroup.com/en/news-centre/press-releases/s3ns-announces-secnumcloud-qualification-premi3ns-its-trusted-cloud)) [[documented]] Legally independent, technically dependent. In the tender above, S3NS was in the group with step 2. Is that good or bad? It depends on what you are afraid of: a foreign court, or the end of updates.
:::

::: predict What is the disadvantage of demanding a high step for everything?
---
It becomes expensive, slow, and often **worse**: fewer models, fewer functions, fewer people who know it. In the end, employees secretly use the private chat program on their phones, and that is step 0. Sort by data and purpose: a high step for patient files, a low one for ideas for the summer party.
:::

::: exercise Choose the step
Which step (0 to 4) do you demand for (a) translating public press releases, (b) a chat for employees with internal documents, (c) evaluating tax records at an authority, (d) controlling a power grid?
---
There is no official solution, but a sensible one: (a) 0 or 1, everything is public anyway. (b) 2, with a contract and a way out. (c) 3: the service must go on even if a provider stops, and only own courts. (d) 3 to 4 for the core, and above all: it must also work **without** AI.
:::

::: quiz Why is the total number of points not enough?
- [ ] Because the weights are wrong
- [x] Because one very weak area can make all the others worthless
- [ ] Because points are hard to calculate
---
First minimum per area, then points.
:::

::: recap
- Five steps from 0 to 4. Nobody at the top so far.
- The minimum in every area counts more than the sum.
- Law and technology can stand on different steps.
- Choose the step according to data and purpose.
:::
