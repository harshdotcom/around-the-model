---
title: "Pattern: at the same time"
lead: Two different ideas look the same from outside. Divide the work to be faster, or give the same work to several to be surer.
---
## Divide

Ten contracts, each to be read for the same five points. They do not need each other, so all ten can be done at once.

```python run type vary
import asyncio, time

async def read_contract(name, seconds=0.2):             # stands for a model call
    await asyncio.sleep(seconds)
    if name == "c7":
        raise ConnectionError("server busy")
    return f"{name}: ends 31 March"

async def all_at_once(names, at_most=4):
    gate = asyncio.Semaphore(at_most)                   # never more than 4 at the same time
    async def one(n):
        async with gate:
            return await read_contract(n)
    return await asyncio.gather(*(one(n) for n in names), return_exceptions=True)

names = [f"c{i}" for i in range(1, 11)]
start = time.time()
results = asyncio.run(all_at_once(names))
print(f"{time.time() - start:.1f} s instead of {len(names) * 0.2:.1f} s")
good = [r for r in results if isinstance(r, str)]
print(len(good), "read, failed:", [n for n, r in zip(names, results) if not isinstance(r, str)])
```

Two details matter in practice. **At most four at once**, otherwise you run into the limits of the server. And one failure must not throw away the nine good results.

## Vote

One question, several independent answers, and the majority counts.

```sketch w=600 h=190 alt="Left, divide: one task is split into three different parts and joined. Right, vote: the same task goes to three and a counter takes the majority."
text(20,24,'divide: faster',{size:19,c:'ref'}); [0,1,2].forEach(i=>{box(90,44+i*44,90,34,'part '+(i+1),{c:'heap',fill:'heap',tc:'ink',size:16}); arrow([44,104],[86,61+i*44]); arrow([184,61+i*44],[226,104])}); text(20,110,'A',{size:22}); text(236,110,'A done',{size:18}); line(310,20,310,180,{c:'dim',dash:true}); text(330,24,'vote: surer',{size:19,c:'ok'}); [['yes','ok'],['yes','ok'],['no','mut']].forEach(([t,c],i)=>{box(396,44+i*44,90,34,t,{c,fill:c,tc:'ink',size:17}); arrow([350,104],[392,61+i*44]); arrow([490,61+i*44],[530,104])}); text(318,110,'A?',{size:22}); text(538,110,'yes',{size:20,c:'ok'})
```

```python run type
from math import comb

def majority(p, n):
    return sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n // 2 + 1, n + 1))

for p in [0.4, 0.6, 0.8, 0.9]:
    print(f"one is right in {p:.0%}: 3 votes {majority(p, 3):.0%}, 5 votes {majority(p, 5):.0%}, 11 votes {majority(p, 11):.0%}")
```

Look at the first line. If each one is more often wrong than right, voting makes it **worse**. The majority strengthens what is there.

And the formula assumes that the votes are **independent**. Three calls to the same model with the same prompt are not. They misunderstand the same sentence in the same way. More independence: other wording, other order of the facts, another model, or a different task ("find a reason against it").

::: predict Three copies check a program for security holes. Copy 1 finds something, the others do not. Majority: "no problem". Good?
---
No. For a **search**, one hit is enough. Collect all findings and check each one separately. The rule for counting follows from the cost of the error: for a search "one is enough", for a decision "the majority", for a payment "all must agree".
:::

## Putting it together is the work

Dividing is easy. Joining is where it goes wrong: two parts contradict each other, both contain the same thing, or nobody was responsible for the gap in between. So before dividing, fix the **form** of the results (same fields, same units) and who decides when they disagree.

::: exercise What may run at the same time?
Preparing a trip: (a) weather, (b) flights, (c) hotel near the conference, (d) hotel near the airport if the flight lands after midnight, (e) summary.
---
(a), (b) and (c) at once. (d) needs the result of (b), so afterwards. (e) at the end. Draw arrows "needs the result of". What has no arrow between it may run together. And booking never runs in parallel with searching.
:::

::: quiz When does voting **not** help?
- [ ] When three are asked instead of five
- [x] When all make the same mistake for the same reason
- [ ] When the questions are simple
---
Several copies of one opinion are one opinion.
:::

::: recap
- Divide for speed, vote for certainty.
- Limit how many run at once, and keep good results when one fails.
- Votes need independence and an ability above 50%.
- Fix the form of the results before you divide.
:::
