---
title: Capacity, worked from start to end
lead: From "we expect 200,000 users" to "we need this much". Six steps with a pencil, and then a program that checks us.
---
## The six steps

```sketch w=600 h=150 alt="Six boxes: users, requests in the busiest hour, tokens per second, what one server can do, number of servers, reserve."
flow(6,30,[['users','soft'],['busiest\nhour','ref'],['tokens a\nsecond','heap'],['one\nserver','own'],['how\nmany','ref'],['reserve','ok']],{gap:16,bh:62,size:16}); text(10,132,'write the assumption beside every number',{size:18,c:'soft'})
```

Kaveri Books grows and expects **200,000** registered users.

1. **Active.** On a normal day 5% come: 10,000 people. (Assumption from last year's shop.)
2. **Requests.** Each asks 3 questions: 30,000 a day. 20% of them in the busiest hour: 6,000. Per second: 6,000 / 3,600 = **1.67**.
3. **Peak in the peak.** Within that hour, it is not even. Take a factor of 2: **3.3 per second**.
4. **Tokens.** 3,000 in and 300 out per question: 10,000 tokens per second to read, **1,000 per second to write**.
5. **One server.** Measured with our own load test: 12,000 reading and 1,500 writing per second within our time limits. (Here: assumed.)
6. **How many.** Reading: 10,000 / 12,000 = 0.83. Writing: 1,000 / 1,500 = 0.67. The larger one decides. At a planned load of 70%: 0.83 / 0.7 = 1.19, so **2 servers**. And one more, so that one may fail: **3**.

```python run type
import math

a = dict(users=200_000, active=0.05, per_person=3, busiest_hour=0.20, burst=2.0,
         tokens_in=3000, tokens_out=300, server_in=12_000, server_out=1_500, plan_load=0.7, spare=1)

def servers(a):
    per_second = a["users"] * a["active"] * a["per_person"] * a["busiest_hour"] / 3600 * a["burst"]
    read = per_second * a["tokens_in"] / a["server_in"]
    write = per_second * a["tokens_out"] / a["server_out"]
    needed = math.ceil(max(read, write) / a["plan_load"])
    return per_second, read, write, needed + a["spare"]

ps, r, w, n = servers(a)
print(f"{ps:.1f} per second, reading needs {r:.2f}, writing {w:.2f} servers -> {n}")

for name, value in [("active", 0.10), ("tokens_in", 6000), ("tokens_out", 600), ("busiest_hour", 0.35)]:
    print(f"if {name} is {value}: {servers(a | {name: value})[3]} servers")
```

The last lines are the most important. They show **which assumption matters**. Measure that one first, and leave the others.

::: predict The prefix cache delivers 70% of the input. Which number changes, and what is the result?
---
Reading: only 30% of 3,000 tokens must be computed, so 0.25 instead of 0.83 servers. Now **writing** decides with 0.67, and 0.67 / 0.7 = 0.95, so 1 server plus 1 spare. The cache has saved a server. (Reading from the cache is not completely free, but close.)
:::

## If you rent by the token

Then the vendor worries about servers. But you have **limits**: so many requests and tokens per minute. The same steps tell you which limit you need: 3.3 per second are 200 requests and 660,000 tokens per minute. Ask for it **before** the launch. It can take days.

::: exercise A festival
For Diwali, the shop expects four times the visitors for three days. Own servers cannot be bought for three days. Name three ways.
---
Rent additional ones by the hour (check in advance that they are available). Send the overflow to a hosted model, tested beforehand. Reduce the work: shorter answers, stored answers for the ten most frequent questions, the smaller model. The third costs nothing and often suffices alone.
:::

::: quiz The largest uncertainty in your plan is the number of tokens per question. What do you do?
- [ ] Buy twice as much to be safe
- [x] Collect 200 real or realistic questions and count
- [ ] Ask the vendor
---
One hour of counting replaces a discussion of weeks.
:::

::: recap
- Users, busiest hour, burst, tokens, one server, reserve.
- Reading and writing are computed separately, and the larger one decides.
- Vary each assumption and measure the one that matters.
- With rented models, the same sum gives the limits to ask for.
:::
