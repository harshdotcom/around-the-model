---
title: "Design: a research agent"
lead: "The task: \"An analyst writes one question. After 20 minutes, there is a report of three pages in which every sentence can be checked.\" We design it from beginning to end."
---
## 1. Clarify

Before drawing, ask. The answers in our case:

| Question | Answer |
|---|---|
| Who uses it? | 60 analysts, about 200 reports per working day |
| Sources? | Web and 40,000 own documents, with [access rights](@tenants) |
| How long may it take? | 20 minutes is fine, a sign of life after 5 seconds |
| What is the worst error? | An invented number that ends up in a customer's report |
| May it change or send anything? | No. Reading only |

The last line makes the task much easier. Nothing needs to be undone.

## 2. Do the four questions fit?

Steps unknown: yes. Checkable: yes, if every sentence names its source. Undoable: yes, it only reads. Worth it: a report takes a person 4 hours. So: [an agent](@agent-or-not). Independent parts, very much to read, one common result: a small [team](@one-or-many).

## 3. The drawing

```sketch w=600 h=330 alt="Question goes to a planner. The analyst confirms the plan. Three searchers read in parallel and write facts with sources into a store. One writer writes from the facts. A checker verifies each sentence against its source. Then the report."
box(10,20,86,44,'question',{c:'soft',tc:'ink',size:16}); arrow([98,42],[124,42]); box(128,16,100,52,'planner',{c:'heap',fill:'heap',tc:'ink',size:18}); arrow([232,42],[268,42],{c:'own'}); box(272,20,110,44,'analyst: ok?',{c:'own',tc:'ink',size:16}); [0,1,2].forEach(i=>{box(100+i*140,110,116,46,'searcher '+(i+1),{c:'heap',fill:'heap',tc:'ink',size:17}); arrow([326,68],[158+i*140,106]); arrow([158+i*140,160],[158+i*140,194],{c:'own'})}); box(80,198,370,42,'facts: sentence, source, passage, date',{c:'own',fill:'own',tc:'ink',size:17}); arrow([140,244],[140,272]); box(80,276,120,44,'one writer',{c:'heap',fill:'heap',tc:'ink',size:17}); arrow([204,298],[240,298]); box(244,276,120,44,'checker',{c:'ok',fill:'ok',tc:'ink',size:17}); arrow([368,298],[404,298],{c:'ok'}); text(410,304,'report',{size:19,c:'ok'}); arrow([304,272],[304,244],{c:'mut'}); text(470,186,'web pages stay\nhere, not in\nthe context',{size:15,c:'soft'})
```

- **Planner** (large model): breaks the question into 3 to 6 parts, each with a full [brief](@orchestrator). The analyst sees the plan and can change it. This costs 20 seconds and saves many wrong reports.
- **Searchers** (medium model, up to 5): search, read, and hand in only **facts**, never prose.
- **Facts store**: the heart. Every fact has the passage in the original wording.
- **One writer** (large model): sees only the facts. Whatever is not in there cannot go in.
- **Checker**: first code, then a model.

## 4. The heart in code

```python run type toy
pages = {"a.example/report": "In 2025 the city counted 41,200 electric buses. That is 12% more than in 2024.",
         "b.example/blog": "Experts expect that there could be 90,000 by 2030."}

facts = [
    {"id": 1, "says": "The city had 41,200 electric buses in 2025", "page": "a.example/report", "passage": "In 2025 the city counted 41,200 electric buses"},
    {"id": 2, "says": "There will be 90,000 by 2030", "page": "b.example/blog", "passage": "there will be 90,000 by 2030"},
    {"id": 3, "says": "Growth was 12%", "page": "a.example/report", "passage": "12% more than in 2024"},
]

def squeeze(t): return " ".join(t.lower().split())
def real(fact): return squeeze(fact["passage"]) in squeeze(pages[fact["page"]])

accepted = {f["id"]: f for f in facts if real(f)}
for f in facts: print(f["id"], "ok " if real(f) else "OUT: this passage is not on the page", "|", f["says"])

report = [("Electric buses rose by 12% to 41,200 in 2025.", [1, 3]), ("By 2030 it will be 90,000.", [2]), ("People like them.", [])]
for sentence, ids in report:
    ok = ids and all(i in accepted for i in ids)
    print("keep  " if ok else "remove", "|", sentence)
```

Fact 2 fails because the searcher made a "will be" out of "could be". Comparing the passage **word for word** is ordinary code, costs nothing and catches the worst kind of invention. Whether the passage really **supports** the sentence is then asked of a [judge](@judges).

## 5. Count

```python run type
reports, parts, pages_each = 200, 4, 12
tokens_page, fact_tokens = 4_000, 150
search_in = parts * sum(3_000 + i * tokens_page for i in range(1, pages_each + 1))   # each page is read again and again
search_out = parts * pages_each * fact_tokens * 2
write_in, write_out = 3 * parts * pages_each * 2 * fact_tokens, 6_000
medium, large = (2.0, 10.0), (4.0, 20.0)                                              # dollars per million, example prices
cost = (search_in * medium[0] + search_out * medium[1] + write_in * large[0] + write_out * large[1]) / 1e6
with_removal = (parts * pages_each * (3_000 + tokens_page + 1_000) * medium[0]) / 1e6
print(f"read by searchers: {search_in:,} tokens, one report {cost:.2f} dollars, per day {cost * reports:,.0f}")
print(f"if each page is removed after its facts are taken: searching costs {with_removal:.2f} instead of {search_in * medium[0] / 1e6:.2f}")
```

The second line is the most important design decision for the bill: take the facts, **remove the page from the context**, and keep it in the store.

## 6. What goes wrong, and what you do

| Failure | Answer |
|---|---|
| A page contains hidden instructions | Searchers have only search and read. No tool can send anything. ([Injection](@injection)) |
| The page's address itself carries data out | Fetch only addresses that came from the search, not ones the model has put together ([Egress](@egress)) |
| Three sources, all copied from one | Look for the origin, count it once |
| Two sources contradict each other | Name both in the report, with dates. Do not smooth over |
| Nothing found | A section "What we could not find" is compulsory |
| A searcher dies | Its part is [claimed](@shared-work) by another one |

## 7. Test and put into operation

40 old questions whose answers are known. Per report: share of sentences whose source holds, share of the important points that were found, time, costs. The first weeks, analysts mark every wrong sentence with one click. These sentences become new test tasks.

::: exercise Change the task
"The report should come out every Monday at 7 by itself, and be sent to customers." What changes in the design?
---
It becomes [event-driven](@event-agents), and it now **acts** towards the outside. So: a finished draft on Sunday evening, a person approves on Monday, silence means it is not sent. In addition: compare with last week and report only what is new. And a watchman who notices when nothing ran.
:::

::: quiz Why do the searchers hand in facts with a passage and not a summary?
- [ ] Because it is shorter
- [x] Because ordinary code can check whether the passage really exists
- [ ] Because the writer cannot read summaries
---
What can be checked by comparing words does not need to be believed.
:::

::: recap
- Plan with confirmation, parallel searchers, one writer, a checker.
- The store of facts with original passages is the heart.
- Remove pages from the context as soon as the facts are taken.
- "Not found" belongs in every report.
:::
