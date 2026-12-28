---
title: "Pattern: the router"
lead: First ask what kind of question it is, then send it to the place that can do exactly this. A good post office instead of one clerk who knows everything a little.
---
## Why sort?

A prompt that covers returns, invoices, technical problems and complaints has forty rules. Each new rule for invoices makes the answers about returns a little worse. If you sort first, each path gets its **own short** prompt, its own tools and its own model.

You have already met it in [Design 1](@case-support). Here is the pattern itself.

```sketch w=600 h=200 alt="A router sends requests to three special paths and one path for everything that does not fit."
box(10,72,90,50,'request',{c:'soft',tc:'ink',size:18}); arrow([104,97],[142,97]); box(146,66,100,62,'router',{c:'ref',fill:'ref',tc:'ink'}); [['returns',14,'heap'],['invoices',60,'heap'],['technical',106,'heap'],['something else -> person',152,'own']].forEach(([t,y,c],i)=>{box(350,y,i==3?224:130,38,t,{c,fill:c,tc:'ink',size:17}); arrow([250,82+i*10],[346,y+19])})
```

## Three ways to sort

1. **By a rule.** If the message comes from the form "invoice", it is an invoice. Free and always right. Look for this first.
2. **By similarity.** Compare the [embedding](@embeddings) with examples. Fast, a few milliseconds.
3. **By a small model** with a list of allowed answers.

```python run type toy
from collections import Counter
import math

examples = {
    "returns": ["i want to send the book back", "return my order please", "can i give it back"],
    "invoices": ["my invoice is wrong", "please send me the bill again", "i paid twice"],
    "technical": ["the app crashes", "i cannot log in", "the page stays white"],
}

def vector(text): return Counter(text.lower().split())
def near(a, b):
    dot = sum(a[w] * b[w] for w in a)
    return dot / (math.sqrt(sum(n * n for n in a.values()) * sum(n * n for n in b.values())) or 1)

def route(text, sure=0.35, ahead=0.10):
    scores = sorted(((max(near(vector(text), vector(e)) for e in es), name) for name, es in examples.items()), reverse=True)
    (best, name), (second, _) = scores[0], scores[1]
    if best < sure or best - second < ahead:
        return f"person (best guess {name}, {best:.2f})"
    return f"{name} ({best:.2f})"

for text in ["please send the bill again", "the app stays white after i log in", "i want my book", "do you like cats"]:
    print(f"{text:<38}{route(text)}")
```

## The most important path is "I do not know"

A router without such a path must choose. So every strange message lands somewhere wrong, and is answered there with full confidence. Two limits help: the best guess must be **good enough**, and it must be clearly **ahead** of the second.

::: predict The router is right in 92% of the cases. The paths behind it in 95%. How good is the whole?
---
At most 0.92 × 0.95 = **87%**. A wrong turn at the beginning cannot be repaired by any path, unless the path itself notices: "This is not an invoice", and sends it **back**. So give each path the possibility to return something.
:::

## When it fails

- **Two wishes in one message.** "The book is damaged **and** the invoice is wrong." Allow the router to give several answers, and handle both.
- **It changes during the conversation.** Sort again when the topic changes, but not after every sentence.
- **Too many drawers.** With 40 categories, even people disagree. If two colleagues sort 100 messages differently in more than 10 cases, the categories are the problem.

::: exercise Test the sorter
How do you test a router, and which number do you look at?
---
200 real messages, sorted by a person. Then a table: rows = right, columns = chosen. Do not look only at the total, but at the **individual mix-ups**. "Complaint sent to returns" may be harmless, "emergency sent to general" is not. Set the limits separately for each category.
:::

::: quiz When is a rule better than a model for sorting?
- [ ] Never, models are more flexible
- [x] When the origin already says what it is, for example a separate form or address
- [ ] When there are many categories
---
Use what you know. A model that guesses what you know already can only make mistakes.
:::

::: recap
- Sort first, then short special paths.
- Rule before similarity before model.
- Always have the path "unsure" and a way back.
- Look at the mix-ups, not only the total.
:::
