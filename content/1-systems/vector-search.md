---
title: Find the nearest among millions
lead: Comparing a question with every text is exact and slow. Searching in a clever order is fast and sometimes misses one. You choose where between the two.
---
## The honest way: look at all

With ten thousand texts, compare with every one. A computer does that in a few milliseconds, the result is exact, and there is nothing to maintain. This is called **brute force**, and it is the right start for most small systems.

::: hand How much is that?
One million texts, 1,024 numbers each, 4 bytes per number. How much memory, and how many multiplications per question?
---
1,000,000 × 1,024 × 4 = about **4.1 GB**. Multiplications: about **one billion**. A modern processor does this in a fraction of a second. With 100 users at once and 100 million texts it no longer works.
:::

## The fast way: look in the right corner

Sort the texts into groups with a centre each. For a question, find the nearest centres and look only into those groups. This is an **inverted file index** (IVF).

```sketch w=600 h=236 alt="Three groups of points with a centre each. A question lies near the border of two groups. Only the nearest group is searched, and one close point in the neighbouring group is missed."
[[110,100,'ref'],[300,90,'heap'],[490,110,'ok']].forEach(([x,y,c],k)=>{shape('ellipse',[x,y,170,150],{c,dash:true}); dot(x,y,c,15); [[-50,-20],[-20,40],[40,-30],[30,30],[-40,10],[60,8]].forEach(([a,b])=>dot(x+a+(k*7)%11,y+b,c,8))}); text(188,196,'question',{size:18,c:'mut'}); dot(214,112,'mut',14); arrow([228,112],[286,95],{c:'mut'}); text(20,226,'searching one group can miss a neighbour',{size:17,c:'soft'})
```

```python run type
import math, random, time
random.seed(3)

points = [[random.gauss(0, 1) for _ in range(16)] for _ in range(20_000)]
def far(a, b): return sum((x - y) ** 2 for x, y in zip(a, b))

centres = random.sample(points, 100)
groups = [[] for _ in centres]
for i, p in enumerate(points):
    groups[min(range(100), key=lambda c: far(p, centres[c]))].append(i)

def search(q, look_into):
    near = sorted(range(100), key=lambda c: far(q, centres[c]))[:look_into]
    pool = [i for c in near for i in groups[c]]
    return set(sorted(pool, key=lambda i: far(q, points[i]))[:10]), len(pool)

questions = [[random.gauss(0, 1) for _ in range(16)] for _ in range(20)]
for look in [1, 5, 20, 100]:
    hits = seen = 0
    for q in questions:
        exact, _ = search(q, 100)
        found, n = search(q, look)
        hits += len(exact & found); seen += n
    print(f"{look:>3} groups: compared {seen // 20:>6} texts, found {hits / 200:.0%} of the true ten nearest")
```

The share found is called **recall**. You pay for recall with comparisons, and the setting is yours. These points are random numbers, which is the hardest case. Real texts form better groups.

The other common method is a graph, **HNSW**: every text knows some near neighbours, and the search walks from neighbour to neighbour, always closer. It is usually better at the same speed and needs more memory.

## Do you need a special database?

| You have | A good start |
|---|---|
| Up to about 100,000 texts | Compare with all, in memory |
| A PostgreSQL database already | Its extension [pgvector](https://github.com/pgvector/pgvector): one database, one set of rights, one backup |
| Hundreds of millions, or very many users | A specialised vector database |

::: idea Filters first
Real questions are "similar to this **and** belonging to this customer **and** not deleted". Test that your database applies such filters during the search. If it takes the ten nearest first and filters afterwards, you may end up with none. And rights are such a filter. They are never optional.
:::

::: exercise A search with holes
Users complain that a new document cannot be found, although it is stored. Name two possible reasons that have nothing to do with the model.
---
The embedding of the document has not been computed yet (a job runs only at night). Or the index has low recall and misses it. Check with brute force: if the exact search finds it, the index is the problem. That comparison should be a test that runs every week.
:::

::: quiz Your index finds 90% of the true nearest texts. What is the first question to ask?
- [ ] How do we get to 100%?
- [x] Do the final answers get worse because of the missing 10%?
- [ ] Which database is faster?
---
If the third-nearest text is as good as the second, nobody loses anything. Measure at the end of the chain. ([RAG, measured](@rag))
:::

::: recap
- Brute force is exact and good up to many thousands of texts.
- Indexes look only at promising places. Recall says how much they find.
- Filters and rights belong inside the search.
- Start with the database you already have.
:::
