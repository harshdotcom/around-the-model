---
title: Meaning as a place on a map
lead: "Car" and "automobile" share no letters that help a computer. An embedding puts both at nearly the same place, and then finding similar things is measuring a distance.
---
## A list of numbers as an address

An **embedding model** reads a text and returns a list of numbers, always equally long. Texts with similar meaning get similar lists. You can think of the list as an address on a map, only with a thousand directions instead of two.

```sketch w=600 h=220 alt="A map with two directions. Car, automobile and lorry lie close together. Poem and novel lie close together, far away from the cars."
arrow([40,200],[560,200],{c:'soft'}); arrow([40,200],[40,16],{c:'soft'}); [['car',120,60],['automobile',150,88],['lorry',96,110]].forEach(([t,x,y])=>{dot(x,y,'ref',11); text(x+12,y+6,t,{size:18})}); [['poem',420,150],['novel',470,120],['a book about cars',300,104]].forEach(([t,x,y],i)=>{dot(x,y,i==2?'own':'heap',11); text(x+12,y+6,t,{size:18})}); text(330,40,'near means similar',{size:19,c:'soft'})
```

## Measure the angle

The usual measure is the **cosine**: how much do two arrows point in the same direction? 1 means the same direction, 0 means nothing in common.

::: hand Cosine of (3, 4) and (4, 3)
Multiply place by place and add, then divide by both lengths. The length of (3, 4) is √(9 + 16) = 5.
---
3×4 + 4×3 = 24. Divided by 5 × 5 = 25: **0.96**. Nearly the same direction.
:::

Let us build a toy that counts words. It is not a learned embedding, but the measuring is the same as with a real one.

```python run type toy
import math
from collections import Counter

def toy_embed(text):
    return Counter(text.lower().split())

def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a)
    length = lambda v: math.sqrt(sum(n * n for n in v.values()))
    return dot / (length(a) * length(b))

question = toy_embed("how do i return a book")
for text in ["you can return a book within 30 days",
             "we ship to all states of india",
             "sending items back is free"]:
    print(f"{cosine(question, toy_embed(text)):.2f}  {text}")
```

::: predict The third sentence would be a good answer. Why does it get 0.00?
---
It shares no word with the question. The toy knows nothing about "sending back" and "return" being the same. This is exactly what a **learned** embedding adds: it has seen millions of texts in which the two were used in the same places.
:::

## Real embedding models

They are small and cheap compared with models that write. A few, read at the end of December 2026:

| Model | Numbers per text | Terms |
|---|---|---|
| [Qwen3-Embedding](https://raw.githubusercontent.com/QwenLM/Qwen3-Embedding/main/README.md) 0.6B, 4B, 8B | 1024, 2560, 4096 | Open, Apache 2.0 |
| [BGE-M3](https://raw.githubusercontent.com/FlagOpen/FlagEmbedding/master/README.md), more than 100 languages | also finds by words | Open, MIT |
| [voyage-4-lite](https://docs.voyageai.com/docs/pricing) | | 0.02 dollars per million tokens |
| [text-embedding-3-large](https://developers.openai.com/api/docs/models/text-embedding-3-large) | | 0.13 dollars per million tokens |

::: trap Two maps do not match
The numbers of one model mean nothing to another. If you change the embedding model, you must compute **every** stored text again. So store the name and version of the model beside each list, and keep the original text.
:::

::: exercise What is it good for?
Name three uses of embeddings that are not a search.
---
Finding duplicates ("this ticket was reported before"). Sorting ("which of our eight topics is this closest to?"). Finding outliers ("this order text is unlike all others"). In each case you only measure distances.
:::

::: quiz Two texts have a cosine of 0.92. What do you know?
- [ ] They say the same thing
- [x] They are about similar things
- [ ] One was copied from the other
---
"The refund was approved" and "the refund was not approved" are very close to each other on every map. Similar is a hint for a search, never a proof.
:::

::: recap
- An embedding turns a text into a fixed list of numbers.
- Similar meaning gives a similar direction, measured by the cosine.
- Different models have different maps. Never mix them.
- Near means "about the same topic", not "the same statement".
:::
