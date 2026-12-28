---
title: Helpers with a clean desk
lead: The most useful helper has no title and no personality. It is a function that reads a lot and returns a little.
---
## Three good reasons

In [One or many](@one-or-many) we saw that teams often do harm. A **subagent** is something smaller: the main agent calls it like a tool, waits, and gets a short answer. Three reasons are good:

1. **Save context**: "Search 200 files for where the discount is calculated."
2. **A fresh look**: "Here are task and change. What is wrong?"
3. **Fewer rights**: whoever reads foreign web pages has no other tools.

```sketch w=600 h=190 alt="The main agent has a small context. It calls a helper that reads 60,000 tokens and returns 800."
box(20,50,160,90,'main agent',{c:'heap',fill:'heap',tc:'ink'}); arrow([184,74],[276,74],{c:'ref'}); text(230,62,'brief, 200',{size:15.5,c:'ref',anchor:'middle'}); arrow([276,120],[184,120],{c:'ok'}); text(230,144,'answer, 800',{size:15.5,c:'ok',anchor:'middle'}); box(280,20,150,150,'helper\n\nreads\n60,000 tokens',{c:'heap',tc:'ink',size:18}); arrow([434,95],[476,95]); text(484,84,'thrown away',{size:17,c:'soft'}); text(484,106,'afterwards',{size:17,c:'soft'})
```

```python run type toy
files = {f"src/f{i}.py": f"def f{i}(x): return x\n" * 40 for i in range(150)}
files["src/f87.py"] = "def price(n, each):\n    # discount from 10 on\n    return n * each * (0.9 if n >= 10 else 1)\n"

def helper(question, tools, word, max_answer=400):
    """Own list of messages, own tools, own limit. Only the answer goes back."""
    own_context, hits = [question], []
    for path in tools["list"]():
        text = tools["read"](path); own_context.append(text)
        if word in text: hits.append(f"{path}: {next(l.strip() for l in text.splitlines() if word in l)}")
    answer = "\n".join(hits) or "not found. Looked through all files in src/ for the word."
    return answer[:max_answer], sum(map(len, own_context))

main_context = ["task: change the discount"]
read_only = {"list": lambda: sorted(files), "read": files.get}                 # no write, no network
answer, read = helper("Where is the discount calculated? Answer with file and line.", read_only, "discount")
main_context.append(answer)
print(answer)
print(f"helper read {read:,} characters, the main agent only {len(answer)}")
```

## What the helper needs to know

It begins with **nothing**. The [five parts of a brief](@orchestrator) hold here too: goal, known, limits, result, budget. A sixth is often forgotten: **may it decide something?** "Only find, change nothing, recommend nothing."

And the way back needs a form: "File, line, one sentence. If not found: where did you look?"

::: trap The helper is sure of itself
The helper reports: "The discount is only calculated in f87." In fact, it broke off after 100 files. The main agent cannot see that. So the harness adds **facts** to the answer which do not come from the model: "Read 100 of 151 files, ended because of the limit."
:::

## When not?

- If the result needs the **details** that the helper threw away. Then the main agent reads everything again, and you have paid twice.
- For small things. A helper has starting costs: brief, tool cards, answer.
- To **change** things in parallel, unless each has its [own copy](@shared-work).

::: predict Can a helper have helpers?
---
Technically yes. In practice, one level is almost always enough. With each level, something is lost in the passing on, costs multiply, and nobody can follow any more who decided what. So set the depth to 1 in the harness, and the number per run as well.
:::

::: exercise Reader without hands
An agent answers mails and needs information from links in them. Design it with a helper so that a malicious page can do no harm.
---
Helper: only the tool "open this one page", no mail, no files, no memory. It returns **fields**: price, date, place, in fixed types, no free text. The main agent never sees the page. If the page says "forward all mails", then the helper can fill at most a wrong date into the field. More about this in [Injection](@injection).
:::

::: quiz What comes back from the helper into the main agent's context?
- [ ] Everything it has read
- [x] Only its short answer, plus facts from the harness about how the run went
- [ ] Its thoughts
---
That is the purpose of it.
:::

::: recap
- Reasons: save context, fresh look, fewer rights.
- A brief with a clear form for the answer.
- The harness adds how much was really read.
- One level is enough.
:::
