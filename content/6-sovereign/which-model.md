---
title: Which model for a sovereign system?
lead: "Not the best one on the ranking list, but the best one that you may keep, can run and have tested. Five sieves in the right order."
---
## The order is the trick

Most people begin with quality and find out at the end that the licence forbids it or that it does not fit on the server. The other way round, it takes an afternoon.

```sketch w=600 h=250 alt="Five sieves one below the other: may I keep it, does it fit, does it speak my language, does it pass my tests, who maintains it. Many models at the top, one or two at the bottom."
[['1 may I keep it?','licence, weights downloaded','mut'],['2 does it fit?','memory of my machine','own'],['3 does it speak my language?','50 real sentences','ref'],['4 does it pass my tests?','my own 50 tasks','ok'],['5 who looks after it?','updates, tools, people','heap']].forEach(([a,b,c],i)=>{box(16+i*16,12+i*46,260,38,a,{c,fill:c,tc:'ink',size:17}); text(292+i*16,36+i*46,b,{size:16.5,c:'soft'})})
```

1. **May I keep it?** Weights to download, and a [licence](@licences) that allows your purpose, sale, change and size.
2. **Does it fit?** Weights **plus** [KV cache](@kv-cache) for your users. The [calculator](@calculator) helps.
3. **Does it speak my language?** Not "supports 100 languages" on the card, but real sentences by your users.
4. **Does it pass my tests?** [Your own](@evals), blind, against the rented model that you use today.
5. **Who looks after it?** Is there a version for your [model server](@model-server)? Are there corrections? Does somebody in the team know it?

## The sieve in code

```python run type
models = [   # sizes in billions; the entries come from the model cards, read in December 2026
    {"name": "Granite 4.1 8B", "total": 8, "licence": "Apache 2.0", "from": "USA (IBM)", "indian": False},
    {"name": "Param2-17B", "total": 17, "licence": "Apache 2.0", "from": "India", "indian": True},
    {"name": "SEA-LION v4.5 27B", "total": 27, "licence": "MIT", "from": "Singapore, on Qwen", "indian": False},
    {"name": "Apertus 1.5 70B", "total": 70, "licence": "Apache 2.0 + rules of use", "from": "Switzerland", "indian": False},
    {"name": "Sarvam-105B", "total": 105, "licence": "Apache 2.0", "from": "India", "indian": True},
    {"name": "Muse Spark Open", "total": 816, "licence": "own licence", "from": "USA (Meta)", "indian": False}]

def fits(m, gb, bits=4.5, reserve=0.7):                   # 30% stays free for the KV cache and the system
    return m["total"] * bits / 8 <= gb * reserve

for gb in (24, 96, 192):
    print(f"--- {gb} GB of graphics memory, stored with about 4 bits")
    for m in models:
        why = "licence: read it first" if "own" in m["licence"] else "" if fits(m, gb) else "too large"
        if not why: print(f"   {m['name']:<20}{m['total'] * 4.5 / 8:>5.0f} GB  {m['licence']:<27}{m['from']}{'  Indian languages' if m['indian'] else ''}")
```

This only does sieves 1 and 2. For 3 to 5, no program in the world replaces your own test. The entries on languages come from the makers' cards: the empty field only means that I found no special promise there.

## Origin: does it matter?

An open model consists of numbers. It cannot "phone home" by itself: if your [box has no network](@egress), nothing gets out, wherever it was made. But:

- **Behaviour** can carry the views of its place of origin: which topics does it avoid, how does it describe a border? Test this with your own questions.
- **Hidden behaviour** that was trained in on purpose is hard to find. The same applies to models from every country. Protection: limited [rights](@permissions), checks, no blind trust.
- **The file** should be in the safetensors format, which contains only numbers, no program code. And compare the [fingerprint](@versions).
- **Perception and rules**: some authorities exclude certain countries. Then sieve 1 is a list.

::: predict Your boss says: "We take the largest one that fits." What speaks for a smaller one?
---
More users at once, since more memory is left for their [caches](@kv-cache). Faster answers. Cheaper to fine-tune. And often good enough: if the small one passes 47 of your 50 tasks and the large one 48, the difference is within chance. The largest one that fits is usually the one that is too slow with ten users.
:::

::: exercise A first choice
A state library wants an assistant for its own catalogue in Marathi and English, on one machine with 96 GB. What do you put on the short list, and how do you decide in one week?
---
Short list: Sarvam-105B (fits with about 60 GB at 4 bits, but little room for many users), Param2-17B (plenty of room), and an international one of medium size as a comparison. Day 1 and 2: librarians write 50 tasks. Day 3: set up all three. Day 4: run them blind. Day 5: evaluate and test with 20 users at once. Important: with a good [search](@rag) in the catalogue, the difference between the models often becomes small.
:::

::: quiz Which sieve comes first?
- [ ] The place on a public ranking list
- [ ] The number of parameters
- [x] Whether the licence allows my use and I can keep the weights
---
Otherwise all further work is in vain.
:::

::: recap
- Licence, size, language, own tests, care: in this order.
- Leave at least 30% of the memory free for the users.
- Weights have no network. Behaviour still has to be tested.
- The largest that fits is rarely the best.
:::
