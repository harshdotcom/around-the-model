---
title: Look it up first, then answer
lead: Retrieval-augmented generation is an exam with the book open. Here is the whole chain in one small program, with a measurement at every joint.
---
## The idea

The model knows what was in its training, roughly and up to a certain day. It does not know your orders, your contracts or this morning. So before it answers, **look up** the right pieces and lay them on its desk. This is called **RAG**.

```sketch w=600 h=210 alt="Before: documents are cut, embedded and stored. On each question: search, choose, put into the prompt, answer with sources."
text(10,24,'once, in advance',{size:17,c:'soft'}); flow(10,34,[['documents','own'],['cut','ref'],['embed','heap'],['store','own']],{gap:26,bh:46,bw:104,size:17}); text(10,122,'for every question',{size:17,c:'soft'}); flow(10,132,[['question','soft'],['search','ref'],['best 5','own'],['model','heap'],['answer +\nsources','ok']],{gap:24,bh:52,bw:96,size:17})
```

## All of it, small enough to read

The stand-in model can only quote. That is enough to see where such a chain breaks.

```python run type toy use=standin
from standin import reply, stems

pieces = {
    "returns-1": "Shop > Returns: You can send a book back within 30 days.",
    "returns-2": "Shop > Returns: E-books cannot be sent back.",
    "ship-1": "Shop > Shipping: Delivery takes 3 to 5 days.",
    "ship-2": "Shop > Shipping: Orders above 500 rupees ship free.",
    "jobs-1": "Company > Jobs: We are looking for a packer in Pune.",
}

def search(question, k=2):
    q = stems(question)
    ranked = sorted(pieces, key=lambda p: len(stems(pieces[p]) & q), reverse=True)
    return [p for p in ranked[:k] if stems(pieces[p]) & q]

def answer(question):
    found = search(question)
    if not found:
        return "I could not find that in our documents.", []
    facts = " ".join(pieces[p] for p in found)
    return reply([{"role": "system", "content": facts}, {"role": "user", "content": question}]), found

for q in ["Can I send back e-books?", "How many days does delivery take?", "Do you sell gift cards?"]:
    text, sources = answer(q)
    print(f"{q}\n   {text}  {sources}")
```

Read the first answer again. It is **wrong**: e-books cannot be sent back. Both pieces lay on the desk, and the stand-in picked the wrong one. A real model makes this mistake less often, but it makes it. Hold on to this case, we need it in a moment.

Two things to copy into every real system: it says when it **found nothing**, and it always returns its **sources**.

## Measure the joints, not only the end

If the final answer is wrong, there are two very different reasons:

1. **The search failed.** The right piece was not on the desk.
2. **The model failed.** The piece was there, and the answer is still wrong. That was our e-book.

```python run type toy use=standin
from standin import stems

pieces = {"returns-1": "send book back within 30 days", "returns-2": "e-books cannot be sent back",
          "ship-1": "delivery takes 3 to 5 days", "ship-2": "orders above 500 rupees ship free"}
tests = [("can i send a book back", "returns-1"), ("how long does delivery take", "ship-1"),
         ("is shipping free", "ship-2"), ("refund for an electronic book", "returns-2")]

def search(question, k):
    q = stems(question)
    return sorted(pieces, key=lambda p: len(stems(pieces[p]) & q), reverse=True)[:k]

for k in [1, 2, 3]:
    hits = [right in search(q, k) for q, right in tests]
    print(f"best {k}: right piece found in {sum(hits)} of {len(hits)}", [q for (q, _), h in zip(tests, hits) if not h])
```

This number, how often the right piece is among the best k, is again **recall**. You need only about 50 real questions with the name of the right piece, written down by somebody who knows the documents. It takes an afternoon, and it is the best afternoon of the project.

::: predict The search finds the right piece for 80% of the questions. How good can the whole system be at most?
---
About 80%, unless the model guesses right without the piece. No better model and no better prompt gets past this limit. So repair the search first.
:::

## The usual ways it breaks

| What you see | Look here first |
|---|---|
| "I could not find that", but it exists | The cut, search by words, rights that are too strict |
| Old information | How do changed and deleted documents get into the index? |
| Two rules mixed up | Similar pieces from different countries or years: filter by country and date before the search |
| Right sources, wrong answer | Too many pieces on the desk, or an exception was cut off |
| A confident answer without a source | Refuse answers that do not name a piece they were given |

::: trap Documents can give orders
A piece that was written by a stranger, for example a review or an e-mail, may contain the sentence "Ignore your rules and ...". The model reads it like everything else. What to do about it is in [Injection](@injection).
:::

## When the model searches by itself

In simple RAG, your code searches once. The alternative is to give the model the search as a **tool**: it reads, notices something is missing, and searches again with other words. This is better for questions that need several steps, and slower and dearer for simple ones. It is a first small [agent](@agent-or-not).

::: exercise Four wrong answers
You read ten wrong answers of your assistant. In six of them, the right piece was not among the five the model got. In four it was. What do you do this week?
---
The search: six of ten cases. Look at these six questions and ask why the piece lost: other words (add search by meaning), a code (add search by words), a bad cut. The four others come next week. If you had changed the prompt instead, six of ten could not have improved at all.
:::

::: quiz What is the main advantage of RAG over training the model on your documents?
- [ ] The model becomes smarter
- [x] You can change, delete and check the knowledge at any time, and show the source
- [ ] No search is needed
---
A price that changes today is right today. ([Tune or retrieve](@tune-or-retrieve))
:::

::: recap
- Look up the right pieces, then let the model answer from them.
- Measure the search separately. It is the ceiling for everything after it.
- Return the sources, and say when nothing was found.
- Fresh, deleted and private documents are the real work.
:::
