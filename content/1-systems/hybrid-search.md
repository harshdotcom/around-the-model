---
title: Two searches are better than one
lead: Meaning finds "money back" when you ask for a refund. Words find "error E-4417". Use both, and let a careful reader sort the result.
---
## What each one misses

| Question | Search by meaning | Search by words |
|---|---|---|
| "How do I get my money back?" | finds "refund" | finds nothing |
| "What is error E-4417?" | finds other errors | finds exactly this one |
| "Asha Menon's contract" | finds some contracts | finds hers |

Codes, names and numbers have no meaning that a map could show. For them, the old search by words is still the best. Its standard formula is **BM25**: a word counts more if it is **rare** in the collection and appears **often** in the text.

```python run type
import math

texts = {"a": "error e-4417 means the printer is out of paper",
         "b": "error e-2100 means the network is down",
         "c": "the printer is in the hall and the paper is in the cupboard"}
docs = {k: t.split() for k, t in texts.items()}
average = sum(map(len, docs.values())) / len(docs)

def bm25(question, k=1.5, b=0.75):
    score = dict.fromkeys(docs, 0.0)
    for w in question.split():
        having = sum(w in d for d in docs.values())
        rare = math.log(1 + (len(docs) - having + 0.5) / (having + 0.5))
        for name, d in docs.items():
            n = d.count(w)
            score[name] += rare * n * (k + 1) / (n + k * (1 - b + b * len(d) / average))
    return {name: round(s, 2) for name, s in score.items()}

print(bm25("the e-4417"))
```

The word "the" appears in all three texts and counts almost nothing. The code appears once and decides everything.

## Join two lists without comparing their points

The points of the two searches have different scales. So ignore them and use only the **places**. Each text gets 1/(60 + place) from each list, and the sums are compared. This is **reciprocal rank fusion**.

```python run type
def fuse(*lists, k=60):
    points = {}
    for ranked in lists:
        for place, name in enumerate(ranked, 1):
            points[name] = points.get(name, 0) + 1 / (k + place)
    return sorted(points, key=points.get, reverse=True)

by_meaning = ["refund rules", "return address", "gift cards", "opening hours"]
by_words = ["return address", "e-4417", "refund rules"]
print(fuse(by_meaning, by_words))
```

::: predict Why does "return address" win, although it was first in only one list?
---
It is high in **both**: place 2 and place 1. "Refund rules" has places 1 and 3. Being good in two independent opinions beats being the best in one. The same idea helps in [voting](@parallel).
:::

## The careful reader

An embedding of the question and an embedding of the text are made separately, without knowing each other. A **reranker** is a model that reads question and text **together** and gives one mark. It is much more precise and much slower. So let the fast searches bring 50, and the reranker choose the best 5.

```sketch w=600 h=140 alt="A million texts go through two fast searches to 50 candidates, then a reranker to the best 5, then the model."
flow(8,40,[['1,000,000\ntexts','own'],['two fast\nsearches','ref'],['50 found','soft'],['reranker','heap'],['best 5','ok']],{gap:30,bh:62,size:17})
```

Open rerankers exist (for example [bge-reranker-v2-m3](https://raw.githubusercontent.com/FlagOpen/FlagEmbedding/master/README.md)), and hosted ones cost a few cents per million tokens. ([Voyage prices](https://docs.voyageai.com/docs/pricing)) [[documented]]

::: exercise Is the reranker worth it?
Without: the right text is among the best 5 in 78% of 200 test questions. With: 91%. It adds 120 milliseconds. Decide for (a) a support chat, (b) a search box that shows results while you type.
---
(a) Yes. 13 more right answers in 100 are worth far more than 0.12 seconds in front of an answer that takes seconds. (b) Probably not while typing. Use it when the user presses Enter.
:::

::: quiz A user searches for the part number "KX-88210" and gets similar numbers, but not this one. What is missing?
- [ ] A larger embedding model
- [x] A search by words beside the search by meaning
- [ ] A longer context
---
To an embedding, one part number is much like another.
:::

::: recap
- Meaning finds other words for the same thing. Words find codes, names and numbers.
- Join the two lists by place, not by points.
- A reranker reads question and text together: precise, slow, for the last 50.
- Measure how often the right text is among those the model gets.
:::
