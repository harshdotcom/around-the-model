---
title: Many customers in one system
lead: One customer must never see another's data, never use up another's share, and never pay another's bill. Three separations, and the first is the one that ends companies.
---
## Separation one: data

A business customer of your product is called a **tenant**. All of them use the same program. So every single access must carry the question "whose?".

The mistake is to rely on everybody remembering a filter. Build it so that it **cannot** be forgotten:

```python run type
class Store:
    """All rows of all customers. Nobody but this class touches them."""
    def __init__(self):
        self._rows = []

    def for_tenant(self, tenant):
        outer = self
        class View:
            def add(self, text): outer._rows.append((tenant, text))
            def search(self, word): return [t for who, t in outer._rows if who == tenant and word in t]
        return View()

store = Store()
kaveri, lotus = store.for_tenant("kaveri"), store.for_tenant("lotus")
kaveri.add("contract with the printer: 9 lakh")
lotus.add("contract with the printer: 7 lakh")
print(kaveri.search("contract"))
```

The assistant for Kaveri gets only the `kaveri` view. It has no function that could reach further, whatever anybody writes into the chat.

Places where this is forgotten most often: the **answer cache** ([key without the customer](@caching)), the **search index**, the **traces**, the **notes**, and files in a shared [sandbox](@what-sandbox).

## Separation two: a fair share

One customer starts an import with 50,000 documents. Everybody else waits. This is the **noisy neighbour**. A **token bucket** helps: each customer has a bucket that slowly fills up, and every request takes something out.

```python run type
class Bucket:
    def __init__(self, per_second, size):
        self.rate, self.size, self.level, self.last = per_second, size, size, 0.0

    def take(self, now, amount):
        self.level = min(self.size, self.level + (now - self.last) * self.rate)
        self.last = now
        if amount <= self.level:
            self.level -= amount
            return "ok"
        return f"wait {(amount - self.level) / self.rate:.0f} s"

buckets = {"kaveri": Bucket(100, 2000), "lotus": Bucket(100, 2000)}
for now, who, tokens in [(0, "lotus", 1800), (1, "lotus", 1800), (1, "kaveri", 500), (20, "lotus", 1800)]:
    print(f"second {now:>2} {who:<7}{tokens:>5} tokens: {buckets[who].take(now, tokens)}")
```

Count **tokens**, not requests. One request can be a hundred times as heavy as another.

## Separation three: the bill

Write the customer into every [trace](@observability). Then the question "what does customer X cost us?" is one line. Often a few customers cause most of the costs, and some of them pay the smallest fee.

::: predict A competitor signs up for your free plan and lets a script ask the longest possible questions all night. Which separation helps?
---
The second: a small bucket for free accounts, and a limit for the length. Gartner predicts that by 2030 most organisations with a public AI will have met an attack that aims at their **bill**. ([September 2026](https://www.gartner.com/en/newsroom/press-releases/2026-09-15-gartner-unveils-top-strategic-predictions-for-2027-and-beyond)) [[forecast]] Set a hard daily limit in money for the whole system as well. A warning by e-mail is not a limit.
:::

::: exercise How far apart?
When is one shared database with a filter enough, and when does a customer need a database or even a server of their own?
---
Shared with a tested filter: most small customers. Own database with an own key: customers whose data are sensitive, or who demand complete deletion. Own servers: banks, hospitals, authorities, or if a law requires it. Every step costs more to run. This is the beginning of the question of [sovereignty](@degrees).
:::

::: quiz Where should the customer's identity come from in a request to the document search?
- [ ] From the prompt
- [ ] From the model's tool call
- [x] From the signed-in session, set by your code
---
What the model writes can be influenced by the text it has read. Identity must not be.
:::

::: recap
- Build views that cannot reach other customers' data.
- Check caches, indexes, traces and notes too.
- Limit tokens per customer with a bucket, and money for the whole.
- Know the cost of each customer.
:::
