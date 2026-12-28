---
title: Keeping results small
lead: The agent asks for one line, the tool returns 4,000. The harness stands between them and decides what gets onto the desk.
---
## A postman with scissors

Between tool and context, put a small function which **every** result has to pass. It does three things: shorten, store, and say where the rest is.

```sketch w=600 h=180 alt="A tool returns 4000 lines. The harness stores all of them in a file and passes on only head, tail and matching lines with a note on where the rest is."
box(10,40,110,70,'tool:\n4,000 lines',{c:'ref',fill:'ref',tc:'ink',size:17}); arrow([124,75],[176,75]); box(180,40,130,70,'harness',{c:'ok',fill:'ok',tc:'ink'}); arrow([314,75],[366,75]); box(370,24,210,104,'first 5 lines\n...\n3 lines with "error"\n...\nlast 5 lines',{c:'heap',fill:'heap',tc:'ink',size:15.5}); arrow([245,114],[245,146],{c:'own'}); text(140,168,'everything in a file: out-7.txt',{size:16.5,c:'own'})
```

```python run type
import pathlib, re

pathlib.Path("out").mkdir(exist_ok=True)
count = 0

def pass_on(text, limit=900, look_for=r"error|failed|warning"):
    """Small things go through unchanged. Of large ones: beginning, end, and lines that look important."""
    global count
    if len(text) <= limit: return text
    count += 1
    file = pathlib.Path(f"out/{count}.txt"); file.write_text(text)
    lines = text.splitlines()
    important = [(i, l) for i, l in enumerate(lines, 1) if re.search(look_for, l, re.I)][:8]
    parts = lines[:3] + [f"... {len(lines) - 6} lines left out ..."] + [f"{i}: {l[:160]}" for i, l in important] + ["..."] + lines[-3:]
    return "\n".join(parts) + f"\n[complete in {file}, {len(lines)} lines. Read a part with read_lines('{file}', from, to)]"

log = [f"test_{i:04} ok" for i in range(1, 4001)]
log[2716] = "test_2717 FAILED: expected 28.12.2026, got 12/28/2026"
log.append("3999 passed, 1 failed in 212 s")
raw = "\n".join(log)
short = pass_on(raw)
print(short); print(f"\n{len(raw):,} -> {len(short)} characters")

def read_lines(path, a, b): return "\n".join(pathlib.Path(path).read_text().splitlines()[a - 1:b])
print(read_lines("out/1.txt", 2716, 2718))
```

Nothing is lost. The agent knows that there is more, and how to get at it.

::: trap Cut off without a word
The worst solution is `text[:5000]`. The agent sees a list that ends at number 87 and **believes that there are 87**. Every shortening must be visible: how many there are, how many are shown, how to get the rest.
:::

## Where shortening is best done

1. **In the tool itself**: `find_orders(customer, limit=10)` with "There are 214, these are the 10 newest."
2. **In the harness**: as above, as a safety net for every tool.
3. **By code of the agent**: it writes a small program that filters. ([Code as a tool](@code-as-tool))
4. **By a helper**: reads everything, reports half a page. ([Subagents](@subagents))

As a point of reference: Anthropic's programming agent cuts any single tool answer at 25,000 tokens. ([Writing tools](https://www.anthropic.com/research/writing-tools-for-agents), September 2025) [[reported]] That is an upper limit for emergencies, not a target.

## Success is quiet, failure is loud

When tests pass: "4,000 passed, 212 s". One line. When they fail: the failed test, what was expected, what came. Many old programs do it exactly the other way round and print a line for every success. Then the postman has to help.

::: predict A tool returns JSON with 50 fields per order. The agent needs 4. Why not simply let it go, the model can read JSON after all?
---
It can. But the 46 other fields cost in **every** following step, distract, and often contain things that are none of the model's business: internal prices, addresses, notes of colleagues. Leaving out is also [data protection](@tenants).
:::

::: exercise Shorten sensibly
What do you show from (a) a web page with 12,000 words, (b) a table with 50,000 rows, (c) a picture of 8 MB?
---
(a) Text without menus and advertising, then the paragraphs that match the question, plus the list of headings. (b) Number of rows, names of the columns with type, 5 sample rows, for numbers the smallest, largest and middle value, and a tool for queries. (c) A small version, and a tool "enlarge this area".
:::

::: quiz What must always stand beside a shortened result?
- [ ] An apology
- [x] That it was shortened, by how much, and how one gets the rest
- [ ] The time of the call
---
Otherwise the part is taken for the whole.
:::

::: recap
- Every result goes through one gate.
- Everything into a file, the essential into the context.
- Shortening is always announced.
- Successes in one line, failures with details.
:::
