---
title: See what it did
lead: "The assistant said something strange yesterday." Can you find that call, see what it read, and repeat it? If not, you are guessing.
---
## One question, many steps

A **trace** is the complete story of one request. It consists of **spans**: one for each step, with a beginning, an end and a few facts.

```sketch w=600 h=210 alt="A trace as bars under one another: the whole request, inside it the search, the model call and the check. The search takes most of the time."
[['request',10,560,'ref'],['search documents',20,330,'own'],['model, 1st call',352,120,'heap'],['check',474,20,'ok'],['model, 2nd call',496,68,'heap']].forEach(([t,x,w,c],i)=>{shape('rectangle',[x,14+i*38,w,28],{c,fill:c}); text(w<130?(i==3?x-8:x-8):x+10,34+i*38,t,{size:16,anchor:w<130?'end':'start'})})
```

In this picture you see at once that the model is not the slow part.

```python run type vary
import contextlib, json, time, uuid

spans = []
@contextlib.contextmanager
def span(name, **facts):
    s = {"trace": trace, "name": name, **facts}
    start = time.perf_counter()
    try:
        yield s
    except Exception as e:
        s["error"] = repr(e); raise
    finally:
        s["ms"] = round((time.perf_counter() - start) * 1000)
        spans.append(s)

trace = uuid.uuid4().hex[:8]
with span("request", user="u-17", version="prompt-12"):
    with span("search", query="return rules") as s:
        time.sleep(0.08); s["found"] = ["returns-1", "returns-2"]
    with span("model", model="standin", tokens_in=412) as s:
        time.sleep(0.03); s["tokens_out"] = 38
for s in spans:
    print(json.dumps(s))
```

The number in `trace` is the same in all lines. If you give it to the user ("Reference 3f9a..."), every complaint leads you straight to the story.

There is an open standard for traces, [OpenTelemetry](https://opentelemetry.io). Its names for model calls were still marked as "in development" in late 2026, so expect them to change. ([Overview](https://www.dash0.com/knowledge/opentelemetry-genai-semantic-conventions-explained)) [[reported]]

## What to write down

For each model call: the model **and its exact version**, the version of the prompt, tokens in, from the cache and out, time to first token and total, why it stopped, the cost, and the names of the documents it got.

::: trap The trace is a treasure for thieves
The complete text of the conversations contains addresses, illnesses, passwords that somebody typed. Keep the full text only as long as you need it (often 14 to 30 days), with few readers, and blank out what you recognise. Numbers without text may stay longer. In India, the coming rules ask for logs to be kept for at least a year **and** for personal data to be deleted, so separate the two early. ([Rules in India](@india-rules))
:::

## From traces to questions

```python run type
import collections
calls = [("v11", 0.004, True), ("v11", 0.005, True), ("v11", 0.004, False), ("v12", 0.011, True),
         ("v12", 0.012, True), ("v12", 0.010, True), ("v12", 0.013, False)]
by = collections.defaultdict(list)
for version, cost, good in calls:
    by[version].append((cost, good))
for version, rows in by.items():
    print(version, f"cost {sum(c for c, _ in rows) / len(rows):.4f}, good {sum(g for _, g in rows)} of {len(rows)}")
```

Because the version was written down, one glance shows that version 12 costs almost three times as much and is not clearly better. Without this field, you would only see "the costs went up".

::: predict A dashboard shows the average of everything as green. The French-speaking users are getting English answers. How do you find out?
---
Only if you can **split** by language. Averages hide small groups. So write down a few properties by which you can split: language, type of question, customer, version. And read twenty complete conversations each week with your own eyes. No dashboard replaces that.
:::

::: exercise What is missing?
A log line says: `ERROR model call failed`. What would you need to repair the cause?
---
Which request (trace number), when, which model and version, how many tokens, what the server said (too many requests? too long? refused?), how often it was tried, and whether the user got an answer in the end.
:::

::: quiz Why is the version of the prompt part of every trace?
- [ ] For the bill
- [x] So that you can connect a change in behaviour with a change in your system
- [ ] The law demands it
---
A change without a version is a change that nobody can undo.
:::

::: recap
- A trace tells the story of one request, step by step.
- Write down versions, tokens, times, cost and which documents were read.
- Full texts are sensitive: few readers, short life.
- Split the numbers, and read real conversations every week.
:::
