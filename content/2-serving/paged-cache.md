---
title: Memory in pages, beginnings shared
lead: Two ideas from old operating systems make room for several times as many users: assign memory in small pages, and store the same beginning only once.
---
## Reserving for the worst case

Nobody knows how long an answer will be. The first servers therefore reserved room for the maximum, for example 8,000 tokens each. Most answers need 300. The rest stood empty.

vLLM introduced **pages**: the memory is divided into small blocks of, say, 16 tokens. A conversation gets a new block only when it needs one. The blocks do not have to lie next to each other; a small table remembers where they are. In the paper, this gave two to four times the throughput at the same latency. ([PagedAttention](https://arxiv.org/abs/2309.06180), 2023) [[documented]]

```python run type
import math

class Pages:
    def __init__(self, total, size=16):
        self.free, self.size, self.table = list(range(total)), size, {}

    def grow(self, chat, tokens):
        blocks = self.table.setdefault(chat, [])
        while len(blocks) * self.size < tokens:
            if not self.free:
                return False
            blocks.append(self.free.pop(0))
        return True

    def done(self, chat):
        self.free += self.table.pop(chat)

memory = Pages(total=12)
memory.grow("A", 40); memory.grow("B", 20); memory.grow("A", 70)
print(memory.table, "free:", len(memory.free))
memory.done("B"); memory.grow("C", 60)
print(memory.table, "free:", len(memory.free))
print("reserving 128 tokens each:", 12 * 16 // 128, "chat fits instead of", len(memory.table))
```

## Share the beginning

All customers of Kaveri Books start with the same 2,000 tokens of rules. If blocks have a table anyway, then many tables can point to the **same** blocks. The rules are stored once, and computed once.

```sketch w=600 h=200 alt="Three conversations point to the same blocks for the rules, and have their own blocks only for their own text."
cells(180,20,['rules','rules','rules','rules'],{cw:64,h:40,c:'ok',size:14}); [['Asha',90,'heap'],['Ravi',130,'ref'],['Meera',170,'own']].forEach(([n,y,c],i)=>{text(10,y+6,n,{size:18}); arrow([64,y],[176,44+i*6],{c:'soft'}); cells(470,y-20,['...','...'],{cw:44,h:30,c,size:14}); arrow([440,44+i*6],[466,y-6],{c:'soft'})}); text(180,84,'stored once',{size:17,c:'ok'})
```

How does the server find them? It computes a **fingerprint** of each block from its tokens **and** the fingerprint of the block before it. Same fingerprint, same beginning.

```python run type
import hashlib

def fingerprints(tokens, size=4):
    marks, before = [], ""
    for i in range(0, len(tokens) - size + 1, size):
        before = hashlib.sha256((before + "|".join(tokens[i:i + size])).encode()).hexdigest()[:6]
        marks.append(before)
    return marks

rules = "you are the helper of kaveri books be short and kind".split() + ["."]
asha = fingerprints(rules + "where is my order".split())
ravi = fingerprints(rules + "can i return this".split())
wrong = fingerprints(["today"] + rules + "where is my order".split())
print(asha); print(ravi); print(wrong)
```

The first three blocks are the same for Asha and Ravi. With one word more at the start, **no** block is the same, although nearly all words are. This is the [rule for prompts](@caching) again, seen from inside the server.

SGLang keeps all beginnings in a tree (**RadixAttention**) and reported up to 6.4 times the throughput for programs with many shared beginnings. ([Paper](https://arxiv.org/abs/2312.07104)) [[documented]] In vLLM, prefix caching is on by default today.

::: trap Sharing can be measured
If a beginning is in the cache, the answer comes faster. A stranger on the same server could guess, letter by letter, what others have sent, by measuring the time. So shared caches must be separated between customers. ([Tenants](@tenants))
:::

## When the memory is full

Then the server throws out the pages nobody has used for the longest time. If that is not enough, it has to interrupt a running conversation and compute it again later. In vLLM the counter `vllm:num_preemptions` shows this. If it grows, you have promised too much.

::: predict You have three servers and a router that gives each request to the next server in turn. What happens to the prefix cache?
---
Each server knows only a third of the beginnings. The second message of a conversation lands on a server that has never seen it, and everything is read again. A good router therefore prefers the server that **already knows** the beginning, unless it is overloaded. ([Kubernetes for models](@kubernetes))
:::

::: exercise What is it worth?
50 users at the same time, 2,000 shared and 1,000 own tokens each, 160 KiB per token. How much memory with and without sharing?
---
Without: 50 × 3,000 × 163,840 bytes = **24.6 GB**. With: (2,000 + 50 × 1,000) × 163,840 = **8.5 GB**. A third.
:::

::: quiz Why is the previous block's fingerprint part of the next one?
- [ ] For more security
- [x] Because the same words after a different beginning have different keys and values
- [ ] To save memory
---
A token's numbers depend on everything before it. So a block is only the same if the whole way there is the same.
:::

::: recap
- Pages: memory only for what exists, no reserve for the maximum.
- Same beginnings are stored and computed once.
- One different token at the start destroys the match.
- Route requests to the server that already knows the beginning.
:::
