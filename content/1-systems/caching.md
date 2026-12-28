---
title: Do not pay twice for the same work
lead: Three caches at three places. The first is free money, the second needs care, and the third can give a customer the wrong answer.
---
## Cache one: the beginning of the prompt

The server keeps the keys and values of what it has read. If your next request **begins with exactly the same tokens**, it can continue from there. This is **prompt caching** or **prefix caching**. At most vendors a cached token costs between a fiftieth and a quarter of a normal one. ([Numbers](@numbers))

```sketch w=600 h=210 alt="Two requests. In the first, rules, tools and documents are the same and only the question differs, so most of it comes from the cache. In the second, a time stamp stands at the beginning, and nothing can be reused."
[['rules',90],['tools',90],['documents',150]].reduce((x,[t,w])=>{box(x,30,w,44,t,{c:'ok',fill:'ok',tc:'ink',size:18});return x+w},10); box(340,30,110,44,'question',{c:'heap',tc:'ink',size:18}); text(462,58,'cache works',{size:18,c:'ok'});
box(10,120,80,44,'10:42',{c:'mut',fill:'mut',tc:'ink',size:18}); [['rules',80],['tools',80],['documents',110]].reduce((x,[t,w])=>{box(x,120,w,44,t,{c:'soft',tc:'ink',size:17});return x+w},90); box(360,120,90,44,'question',{c:'heap',tc:'ink',size:17}); text(462,148,'all new',{size:18,c:'mut'}); text(10,196,'one changed token at the start, and all after it is read again',{size:16.5,c:'soft'})
```

The rule follows from [attention](@attention): a token sees only what comes before it. So put **what never changes first** and what changes last: rules, tools, documents, conversation, question.

```python run type
def reused(old, new):
    n = 0
    while n < min(len(old), len(new)) and old[n] == new[n]:
        n += 1
    return n

rules = ["rule"] * 900
good_1, good_2 = rules + ["10:41", "Hello"], rules + ["10:42", "Where", "is", "it"]
bad_1, bad_2 = ["10:41"] + rules + ["Hello"], ["10:42"] + rules + ["Where", "is", "it"]

print("time at the end:  ", reused(good_1, good_2), "of", len(good_2), "tokens reused")
print("time at the start:", reused(bad_1, bad_2), "of", len(bad_2), "tokens reused")
```

Typical things that break the cache without anybody noticing: a date in the first line, the user's name in the rules, tools listed in a different order each time, a random number.

::: hand What is it worth?
10,000 tokens of rules and documents, 200 of question, 100,000 requests a month. Input costs 2.00 per million, cached 0.20. How much per month with and without the cache? Leave the output out.
---
Without: 10,200 × 100,000 × 2.00 / 1,000,000 = **2,040**. With: (200 × 2.00 + 10,000 × 0.20) × 100,000 / 1,000,000 = **240**. The change that saves 1,800 a month is moving a line of text from the top to the bottom.
:::

## Cache two: the whole answer

If exactly the same question comes again, and the answer cannot have changed, you do not need a model at all. The key of the cache must contain **everything that could change the answer**.

```python run type
import hashlib, json

store = {}
def key(question, user_can_see, model, documents_version):
    parts = [question.strip().lower(), sorted(user_can_see), model, documents_version]
    return hashlib.sha256(json.dumps(parts).encode()).hexdigest()[:12]

store[key("Return rules?", ["public"], "m-7", 12)] = "30 days."
print(store.get(key("return rules? ", ["public"], "m-7", 12)))
print(store.get(key("return rules?", ["public"], "m-7", 13)))          # new documents
print(store.get(key("return rules?", ["public", "staff"], "m-7", 12)))  # other rights
```

::: predict What happens if you leave `user_can_see` out of the key?
---
An employee asks first and gets an answer with internal information. It is stored. Then a customer asks the same question and gets it from the cache. Many real leaks look exactly like this. Rights belong into the key, or private answers do not belong into the cache.
:::

## Cache three: similar questions

A **semantic cache** also answers when the new question only **means** about the same. It uses [embeddings](@embeddings) to find similar ones.

::: trap Similar is not the same
"Can I return a book after 30 days?" and "Can I return a book **within** 30 days?" are very similar. The answers are opposite. A semantic cache is right for harmless and frequent questions, with a high threshold and a test for exactly such pairs. For money, health and law, leave it out.
:::

::: exercise Find the broken cache
A team reports: "Our cache hit rate fell from 85% to 3% on Tuesday. We changed nothing in the prompt, only added a new tool." What happened?
---
The tools stand near the beginning. A new tool, or a different order, changes the tokens there, and everything behind it becomes new. That is normal **once**. If it stays at 3%, then something changes with every request: probably the tools are now listed in a random order. Sort them.
:::

::: quiz Which prompt can use the prefix cache best?
- [ ] Question, documents, rules
- [ ] Today's date, rules, documents, question
- [x] Rules, documents, conversation, question
---
From "never changes" to "always changes".
:::

::: recap
- The prefix cache works only from the first token on, and only for identical tokens.
- Stable things first, changing things last.
- The key of an answer cache holds everything that can change the answer, above all the user's rights.
- Similar questions can have opposite answers.
:::
