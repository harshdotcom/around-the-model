---
title: Letting it change things
lead: An agent changes one line in a file of 800. How? There are three ways, and all three fail in a different manner.
---
## Three ways

| Way | How | Weakness |
|---|---|---|
| **Write everything anew** | The model writes all 800 lines | Slow, expensive, and small things change "along the way" |
| **By line number** | "Replace line 412" | After the first change, all numbers are wrong |
| **Find and replace** | "This old piece becomes this new piece" | The old piece must fit exactly and occur only once |

The third has proved itself for files. Which form a model masters best depends on its training: the company Cursor reports that it gives every model the form it knows. ([Cursor](https://cursor.com/blog/continually-improving-agent-harness), April 2026) [[reported]]

```python run type
import difflib, pathlib

seen = {}                                                       # which version has the agent read?
def read(path):
    seen[path] = pathlib.Path(path).read_text(); return seen[path]

def edit(path, old, new):
    p = pathlib.Path(path)
    if path not in seen: return "refused: read the file first"
    text = p.read_text()
    if text != seen[path]: return "refused: somebody has changed the file since you read it. Read it again."
    n = text.count(old)
    if n == 0:
        near = difflib.get_close_matches(old.strip().splitlines()[0], [l.strip() for l in text.splitlines()], 1, 0.6)
        return f"not found.{f' Did you mean: {near[0]!r}?' if near else ''} Copy the text exactly, including spaces."
    if n > 1: return f"found {n} times. Add a line before or after it so that it is unique."
    p.write_text(text.replace(old, new)); seen[path] = p.read_text()
    diff = difflib.unified_diff(text.splitlines(), seen[path].splitlines(), lineterm="", n=0)
    return "changed:\n" + "\n".join(l for l in diff if l[:1] in "+-" and l[:3] not in ("+++", "---"))

pathlib.Path("shop.py").write_text("TAX = 0.18\n\ndef net(x):\n    return x / 1.18\n\ndef gross(x):\n    return x * 1.18\n")
print("1", edit("shop.py", "1.18", "(1 + TAX)")); read("shop.py")
print("2", edit("shop.py", "1.18", "(1 + TAX)"))
print("3", edit("shop.py", "return x/1.18", "return x / (1 + TAX)"))
print("4", edit("shop.py", "return x / 1.18", "return x / (1 + TAX)"))
pathlib.Path("shop.py").write_text("# Ravi was here\n" + pathlib.Path("shop.py").read_text())
print("5", edit("shop.py", "return x * 1.18", "return x * (1 + TAX)"))
```

Five calls, four refusals that help. **Read before write** and **only if nothing has changed** prevent the two most common accidents: overwriting something one never saw, and overwriting somebody else's work.

## Check at once

Directly after the change, the tool can run a quick check itself and append the result: does the file still compile? Is the JSON still valid? Then the agent notices a missing bracket after one second and not after ten steps.

```python run type
import json
def save_json(text):
    try: json.loads(text)
    except json.JSONDecodeError as e:
        lines = text.splitlines()
        return f"NOT saved. Line {e.lineno}: {e.msg}. There it says: {lines[e.lineno - 1].strip()!r}"
    return "saved"
print(save_json('{\n "price": 100\n "tax": 18\n}'))
```

## Beyond files

The same three rules apply to every record: customer data, calendar, tickets.

- **Read before write.**
- **Save only if the version is still the same.** ([Shared work](@shared-work))
- **Show the difference**, not only "OK".

```sketch w=600 h=130 alt="Read with version 7, change, save only if version is still 7, and show the difference."
flow(12,30,[['read\nversion 7','ref'],['change','heap'],['still\nversion 7?','ok'],['save','own'],['show the\ndifference','ref']],{gap:28,bh:62,size:17})
```

::: predict The agent should rename a function that occurs in 60 files. 60 single changes?
---
No. This is a job for a tool that already exists: the rename function of the programming environment, or a small script. It is exact, takes a second and costs one call. A good harness offers such tools, and the agent only needs to know **when** to take them.
:::

::: exercise Undo
Build the idea: how can **any** change of the agent be taken back, even the tenth last?
---
Before each change, save the old version, with number, time and step. The simplest: a Git commit after each successful step, in a separate branch. `undo(step)` goes back. For records in databases: a table of changes with old and new value. It is also the list of actions that you need when [rolling back](@agent-deploy).
:::

::: quiz Why does the tool refuse if the old piece occurs twice?
- [x] Because it is not clear which one is meant, and guessing destroys something
- [ ] Because it would be slow
- [ ] Because of the tokens
---
A refusal costs one step. A wrong change that nobody notices costs a day.
:::

::: recap
- Find and replace, exact and unique.
- Read before write. Refuse if something has changed.
- Return the difference and a quick check at once.
- Every change can be undone.
:::
