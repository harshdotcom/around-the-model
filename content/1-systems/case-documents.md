---
title: "Design 2: questions to 400,000 documents"
lead: A company wants to ask its own files anything. The search is the easy half. Who may see what, and what is still true, is the hard one.
---
## The task

An engineering firm in Pune has 400,000 documents: plans, contracts, e-mails, minutes. 900 employees should be able to ask: "Which concrete did we use for the bridge near Satara, and who approved it?"

**If it goes wrong:** An intern reads the salary list. Or somebody builds with an outdated plan. Both are serious, so these two decide the design.

## Two halves

```sketch w=600 h=300 alt="Upper half, once per document: read, cut, add title date and rights, embed, store. Lower half, per question: who is asking, search with filter, rerank, answer with sources, open the original."
text(10,24,'once for each document, and again when it changes',{size:17,c:'soft'}); flow(8,36,[['read','ref'],['cut','ref'],['title, date,\nrights','own'],['embed','heap'],['index','own']],{gap:22,bh:56,size:16.5});
text(10,144,'for each question',{size:17,c:'soft'}); flow(8,156,[['who asks?','ok'],['search only\nwhat they\nmay see','ok'],['best 6','ref'],['answer','heap'],['sources\nto open','own']],{gap:22,bh:76,size:16}); text(10,274,'the rights are checked before the search, not after the answer',{size:18,c:'ok'})
```

## How big is it?

::: hand The index
400,000 documents with 12 pieces each. 1,024 numbers per piece, 4 bytes each. Text about 2,000 bytes per piece. How large are vectors and texts? What does embedding everything once cost at 0.02 dollars per million tokens and 450 tokens per piece?
---
Pieces: 4.8 million. Vectors: 4.8 million × 4,096 bytes = **19.7 GB**. Texts: 4.8 million × 2,000 = **9.6 GB**. Embedding: 4.8 million × 450 = 2.16 billion tokens × 0.02 / 1 million = **43 dollars**. It fits on one good computer. The expensive part is people's time, not storage.
:::

```python run
pieces = 400_000 * 12
print(f"vectors {pieces * 1024 * 4 / 1e9:.1f} GB, texts {pieces * 2000 / 1e9:.1f} GB, embedding {pieces * 450 / 1e6 * 0.02:.0f} dollars")
print(f"with 1 byte per number: {pieces * 1024 / 1e9:.1f} GB")
```

## Rights, done properly

Each piece carries the groups that may read it. The search gets the groups of the person **from the login system** and looks only there.

```python run type
pieces = [
    {"id": 1, "text": "bridge satara concrete M40 approved by R. Kulkarni", "groups": {"engineers"}, "until": None},
    {"id": 2, "text": "bridge satara concrete M35", "groups": {"engineers"}, "until": "2024-05-02"},
    {"id": 3, "text": "salary list bridge team", "groups": {"hr"}, "until": None},
]
people = {"dev": {"engineers"}, "nita": {"engineers", "hr"}, "guest": set()}

def search(person, words, today="2026-12-28"):
    allowed = [p for p in pieces if p["groups"] & people[person]]                    # rights first
    valid = [p for p in allowed if p["until"] is None or p["until"] > today]        # then: still true?
    return [p["id"] for p in valid if set(words.split()) & set(p["text"].split())]

for person in people:
    print(f"{person:<6}", search(person, "bridge concrete"))
```

Dev does not see the salary list, not even that it exists. Nobody sees the outdated M35.

::: predict An employee leaves the group "engineers" at 9:00. The rights in the index are updated every night. What can they read at 14:00?
---
Everything as before, until the night. So check a second time, at the moment of the answer, directly at the source, for the six pieces that were found. Six checks are cheap. And a removal of rights must be able to push itself through at once.
:::

## What is still true?

Four rules that need no AI:

1. A new version **ends** the old one: the old piece gets an "until" date.
2. A deleted document disappears from the index within minutes. There is a test for this.
3. Every answer shows the **date** of its sources.
4. If two sources contradict each other, the answer says so instead of choosing.

## The answer

The prompt demands: only from the given pieces, each statement with its number, "not found" if it is not there. Then code checks that the numbers in the answer really exist. The employee can open the original with one click, at the right page.

::: trap Scanned plans
A quarter of the documents are photographs of paper. If the reading step fails silently, they are simply missing, and nobody notices. Count for every document: pages in, letters out. A 30-page contract with 200 letters was not read.
:::

::: exercise Measure it
How do you find out in one week whether the system is good enough?
---
Three employees from different departments each write 25 questions they really had last month, together with the right document. First measure the search: is the right document among the best six? Then the answers: right, wrong, or honestly "not found"? Then the forbidden: 20 questions by people without the rights. The result must be zero hits, not "few".
:::

::: quiz Where does the filter for the rights belong?
- [ ] In the prompt: "do not show anything confidential"
- [ ] In a check of the finished answer
- [x] In the search itself, before a piece reaches the model
---
What the model never saw, it cannot give away, not even in a summary or a hint.
:::

::: recap
- Two halves: preparing documents, and answering questions.
- Every piece carries rights, date and origin.
- Rights before the search, and once more before the answer.
- Count what was not read. Test the forbidden questions too.
:::
