---
title: Choose a model without believing anyone
lead: There are thousands of models, and each is "the best". A method with four sieves leaves you with two or three, and then your own test decides.
---
## Four sieves, in this order

```sketch w=600 h=284 alt="Four sieves from top to bottom: allowed, possible, good enough, affordable. Many models fall in at the top, two remain."
[['allowed?','licence, law, who may see the data',14,'mut'],['possible?','language, length, tools, size of the machine',74,'own'],['good enough?','your own 50 tasks',134,'ok'],['cheapest?','cost per finished task, speed',194,'ref']].forEach(([a,b,y,c],i)=>{box(20+i*22,y,170,44,a,{c,fill:c,tc:'ink',size:18}); text(206+i*22,y+28,b,{size:16.5,c:'soft'})}); text(20,274,'thousands at the top, two or three at the bottom',{size:18})
```

1. **Allowed?** May the data leave your house or your country? Does the [licence](@licences) allow your use? This sieve is first because no quality can repair a "no".
2. **Possible?** Your languages, the length of your texts, tools, images. For your own machine: does it [fit](@sizing)?
3. **Good enough?** Your own 50 tasks. Not a public list.
4. **Cheapest?** Among those that pass, by [cost per finished task](@price) and speed.

Most people start with number 3, with somebody else's test, and find out about number 1 in the week before the launch.

## The sieves as a program

```python run type
candidates = [   # invented names and numbers: fill in your own
    dict(name="Giant-H", open=False, hindi=True,  gb=None, passed=0.94, cost=0.0210),
    dict(name="Mid-H",   open=False, hindi=True,  gb=None, passed=0.90, cost=0.0060),
    dict(name="Open-120", open=True, hindi=True,  gb=62,   passed=0.88, cost=0.0035),
    dict(name="Open-30",  open=True, hindi=True,  gb=17,   passed=0.86, cost=0.0009),
    dict(name="Open-8",   open=True, hindi=False, gb=5,    passed=0.71, cost=0.0002),
]

def sieve(rows, name, keep):
    left = [r for r in rows if keep(r)]
    print(f"{name:<12} {', '.join(r['name'] for r in left) or 'nobody'}")
    return left

must_stay_home = True
rows = sieve(candidates, "allowed", lambda r: r["open"] or not must_stay_home)
rows = sieve(rows, "possible", lambda r: r["hindi"] and (r["gb"] or 0) < 70)
rows = sieve(rows, "good enough", lambda r: r["passed"] >= 0.85)
print("choice:     ", min(rows, key=lambda r: r["cost"])["name"])
```

Set `must_stay_home` to `False` and look again. The best model does not win. The cheapest that is good enough wins.

::: predict Where does the 0.85 come from?
---
From you, **before** the test. It follows from what happens after a mistake. If a person checks every answer anyway, 0.85 may be plenty. If the answer goes straight to a customer, perhaps 0.97 is not enough. Whoever sets the bar after seeing the results always finds that the favourite passes.
:::

## What public rankings are good for

For the **long list** at the top. They say roughly which class a model plays in. For your decision they are too far away: other tasks, other languages, often another [harness](@harness-evals), and sometimes simply [wrong](@benchmarks).

## Choose the way out, too

You will change the model. At the end of 2026, a hosted model sometimes lives for only a few months. So:

- Talk to models through **one** place in your code ([gateway](@reference-design)).
- Prefer the widely understood message format. Avoid special functions unless they bring you a lot.
- Keep the 50 tasks. With them, a change takes a day instead of a quarter.
- Write down **why** you chose. In half a year nobody remembers.

::: exercise Your first sieve
An accountant's office wants to summarise clients' letters in Marathi and English. Two sentences for each sieve.
---
Allowed: clients' financial data, so either an own machine or a provider with a contract, no use for training, and a known place. Possible: Marathi must be good, letters up to 5 pages, scans need reading first. Good enough: 50 real old letters with a summary by a colleague; amounts and deadlines must be right in all 50. Cheapest: 40 letters a day is nothing, so cost hardly counts, and convenience and safety do.
:::

::: quiz Which sieve comes first?
- [ ] The score in a well-known ranking
- [x] Whether data and licence allow it at all
- [ ] The price
---
It is the only one that cannot be repaired by effort.
:::

::: recap
- Allowed, possible, good enough, cheapest.
- Set the bar before the test.
- Rankings fill the long list, your tasks decide.
- Build so that you can change the model in a day.
:::
