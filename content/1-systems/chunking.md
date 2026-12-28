---
title: Cut documents so that each piece makes sense
lead: A search finds pieces, not documents. How you cut decides more about the quality of the answers than which model you use.
---
## A bad cut

The handbook says: "Returns are free within 30 days. This does not apply to e-books." If the cut falls between the two sentences, the search finds the first piece, and your assistant promises a refund for an e-book.

```sketch w=600 h=170 alt="A document cut into fixed pieces breaks a rule in two. Cut at headings, the rule stays together and carries its title."
text(10,26,'every 60 letters',{size:18}); box(10,40,260,34,'Returns are free within 30',{c:'mut',tc:'ink',size:16}); box(10,78,260,34,'days. This does not apply to',{c:'mut',tc:'ink',size:16}); box(10,116,260,34,'e-books. Shipping costs',{c:'mut',tc:'ink',size:16}); text(320,26,'at the headings',{size:18}); box(320,40,270,72,'Shop > Returns\nfree for 30 days, not for e-books',{c:'ok',fill:'ok',tc:'ink',size:15.5}); box(320,118,270,38,'Shop > Shipping ...',{c:'ok',fill:'ok',tc:'ink',size:16})
```

## Three rules for good pieces

1. **Cut where the author cut**: at headings, paragraphs, table rows, functions in code.
2. **Give each piece its address**: the title of the document and the headings above it. "This does not apply to e-books" is useless without "Returns".
3. **Let neighbours overlap a little** if there are no headings.

```python run type
handbook = """# Returns
Returns are free within 30 days.
This does not apply to e-books.
# Shipping
Shipping costs 40 rupees.
Orders above 500 rupees ship free."""

def by_length(text, size):
    text = text.replace("\n", " ")
    return [text[i:i + size] for i in range(0, len(text), size)]

def by_heading(text, title):
    pieces = []
    for block in text.split("# ")[1:]:
        head, body = block.split("\n", 1)
        pieces.append(f"{title} > {head}: " + body.replace("\n", " ").strip())
    return pieces

for p in by_length(handbook, 60): print("  length: ", repr(p))
for p in by_heading(handbook, "Shop handbook"): print("  heading:", repr(p))
```

## How long should a piece be?

There is a real conflict:

- **Short pieces** are found more precisely, because each is about one thing. But they lack the surroundings.
- **Long pieces** have the surroundings, but their embedding is an average of many topics, and near to nothing in particular.

A good answer is to **search small and read large**: search in short pieces, and then give the model the whole section the hit belongs to.

::: predict A table with 200 prices is cut into pieces of 20 rows. What is missing in pieces 2 to 10?
---
The headline of the table. "| 40 | 3 | yes |" means nothing without the names of the columns. Repeat the headline in each piece, or better: put tables into a real database and let the model ask it with a [tool](@tools).
:::

::: exercise Your own document
Take a contract or manual you have. Find one sentence that would be **dangerous** without its neighbours.
---
Look for "except", "unless", "only if", "the above", "this does not apply". Search your document for these words and check that each stays together with what it limits. This is a five-minute test that finds most bad cuts.
:::

::: quiz The search finds the right piece, but the answer is still wrong because an exception is missing. What do you change first?
- [ ] The model
- [ ] The embedding
- [x] The cut, or what is handed over along with the hit
---
Read what the model actually got. If the exception was not in it, no model could have known it.
:::

::: recap
- Cut at the borders of meaning.
- Every piece carries the title and headings it stands under.
- Search small, read large.
- Look for "except" and "unless" on both sides of a cut.
:::
