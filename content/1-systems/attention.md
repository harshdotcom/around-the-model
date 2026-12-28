---
title: Attention, with four numbers
lead: To choose the next token, the model has to look back at the right earlier ones. Attention is the sum that does it, and it explains the memory bill of every model server.
---
## Which word matters?

"The book that Asha ordered on Monday has arrived." What has arrived? The book, six words earlier. The model needs a way for "arrived" to ask all earlier words: "Which of you is the thing that can arrive?"

Every token gets three small lists of numbers:

- a **query**: what am I looking for?
- a **key**: what do I have to offer?
- a **value**: what do I pass on if I am chosen?

```sketch w=600 h=244 alt="The token arrived sends its query to the keys of book, Asha and Monday. Book gets the weight 0.84 and passes on most of its value."
box(400,20,160,46,'arrived',{c:'heap',fill:'heap',tc:'ink'}); text(420,92,'query: what arrives?',{size:16,c:'heap'});
[['book','0.84',20,'heap'],['Asha','0.11',150,'dim'],['Monday','0.04',280,'dim']].forEach(([t,w,x,c],i)=>{box(x,140,100,44,t,{c:'ref',tc:'ink'}); text(x+50,206,'key + value',{size:15,c:'soft',anchor:'middle'}); arrow([430,70],[x+60,136],{c,sw:i?1.6:3.4}); text(x+50,232,w,{size:20,c:i?'soft':'heap',anchor:'middle'})})
```

The sum: multiply the query with each key, turn the results into shares that add up to one, and mix the values with these shares.

## By hand, then by program

Take lists of two numbers. The query of "arrived" is (2, 1). The keys are: book (2, 1), Asha (1, 1), Monday (0, 2).

::: hand Compute the three matches
Multiply place by place and add: query · key.
---
book: 2×2 + 1×1 = **5**. Asha: 2×1 + 1×1 = **3**. Monday: 2×0 + 1×2 = **2**.
:::

```python run type
import math

query = (2, 1)
keys = {"book": (2, 1), "Asha": (1, 1), "Monday": (0, 2)}
values = {"book": 10.0, "Asha": 4.0, "Monday": 1.0}

match = {w: sum(q * k for q, k in zip(query, key)) for w, key in keys.items()}
total = sum(math.exp(m) for m in match.values())
share = {w: math.exp(m) / total for w, m in match.items()}

print("matches:", match)
print("shares: ", {w: round(s, 2) for w, s in share.items()})
print("mixed value:", round(sum(share[w] * values[w] for w in values), 2))
```

The step with `exp` is called **softmax**. It makes every number positive and lets the best match win clearly.

A real model does this with longer lists, many times side by side (each one is a **head**), and layer after layer. Granite 4.1, a small open model by IBM, has 40 layers with 32 heads each. ([Its configuration file](https://huggingface.co/ibm-granite/granite-4.1-8b/raw/main/config.json)) [[documented]]

## Why the server needs so much memory

Look at what a new token needs from the old ones: their **keys** and their **values**. Not their queries. And the keys and values of old tokens never change, because each token only looks back.

So the server computes them once and keeps them. This store is the **KV cache**. Without it, every new token would mean computing all earlier ones again.

```python run
def work(tokens_in_text, new_tokens, keep):
    steps = 0
    for i in range(new_tokens):
        length = tokens_in_text + i
        steps += 1 if keep else length      # tokens that must be computed for this step
    return steps + (tokens_in_text if keep else 0)

for n in [100, 1000, 10000]:
    print(f"{n:>6} tokens in, 500 out:  without cache {work(n, 500, False):>9,}   with cache {work(n, 500, True):>7,}")
```

The price of the saved work is memory: two lists per token, per layer. For long conversations with many users it can be more than the model itself. In [The KV cache by hand](@kv-cache) you will compute it to the last byte.

::: exercise Who may look at whom?
Why can the keys and values of token 5 be kept when token 6 arrives, but not if somebody changes token 3?
---
Token 5 looked back at tokens 1 to 4. Token 6 comes later, so nothing that token 5 saw has changed. If token 3 changes, tokens 4, 5 and all later ones would have seen something else, and must be computed again. This is the reason why **the beginning of a prompt should stay the same** between requests, which is worth a lot of money. ([Caching](@caching))
:::

::: quiz What does the KV cache hold?
- [ ] The answers to earlier questions
- [x] The keys and values of every token so far, for every layer
- [ ] The words of the tokenizer
---
It is a working memory for one conversation. It has nothing to do with facts the model "knows".
:::

::: recap
- A token asks earlier tokens with its query, their keys answer, their values are mixed.
- Heads do this side by side, layers one after the other.
- Keys and values of old tokens never change, so they are kept: the KV cache.
- Change something early, and everything after it must be computed again.
:::
