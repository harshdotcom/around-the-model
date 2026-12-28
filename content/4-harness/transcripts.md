---
title: Reading what it did
lead: The most important tool of a harness engineer is patience. Read 20 complete runs from beginning to end, and you will know more than after a week of statistics.
---
## Everything is in the log

A transcript is the complete story of a run: what the model saw, what it wanted, what the tool answered, how long it took, what it cost. If you have built the [log](@agent-state), you have it already.

Do not read only the failures. Read **ten bad, five good, five expensive** ones.

## What to look for

```python run type
from collections import Counter

run = [  # (tool, input, tokens back, ok)
    ("search", "discount", 9000, True), ("open", "a.py", 4000, True), ("open", "a.py", 4000, True), ("search", "discount", 9000, True),
    ("edit", "a.py", 30, False), ("edit", "a.py", 30, False), ("open", "a.py", 4000, True), ("edit", "a.py", 40, True),
    ("say_done", "", 0, True)]

def findings(run):
    calls = Counter((t, i) for t, i, _, _ in run)
    total = sum(n for _, _, n, _ in run)
    big = Counter()
    for t, _, n, _ in run: big[t] += n
    yield f"{len(run)} steps, {total:,} tokens of results, {big.most_common(1)[0][1] / total:.0%} of them from '{big.most_common(1)[0][0]}'"
    for (t, i), n in calls.items():
        if n > 2 or (n > 1 and t == "search"): yield f"repeated {n} times: {t}({i!r})  -> does it forget the result, or does the message not help?"
    fails = [t for t, _, _, ok in run if not ok]
    if fails: yield f"failed: {dict(Counter(fails))}  -> read the error text with the eyes of the model"
    names = [t for t, *_ in run]
    if "say_done" in names and "test" not in names[:names.index("say_done")]: yield "said 'done' without ever testing"

for f in findings(run): print("-", f)
```

Such a small program shows you **where** to look. The reading itself it does not replace.

## Put on its glasses

The most important question at each strange step: "**What did the model see at this moment?**" Not: what do I know. Take exactly the text that was in the context and read only that. Very often you find:

- the decisive line was cut off,
- two instructions contradicted each other,
- the error text said nothing,
- the right tool sounded wrong.

In most cases, the step is then quite understandable.

```sketch w=600 h=170 alt="From twenty transcripts, notes on slips are sorted into piles. The largest pile gets a change, then it is measured."
flow(12,40,[['read 20\nruns','heap'],['one note\nper slip','own'],['sort into\npiles','own'],['change\nlargest','ref'],['measure','ok']],{gap:26,bh:66,size:17}); arrow([540,112],[60,112],{c:'soft',bend:-.12}); text(300,160,'and again next week',{size:16.5,c:'soft',anchor:'middle'})
```

## From slips to a list

1. Write a note for every slip in your own words: "searched for 'rebate' instead of 'discount'".
2. **Then** sort into piles. Do not invent the categories beforehand.
3. Count. Usually, three piles contain two thirds of all slips.
4. Take the largest. Find the cause with the [staircase](@guides-sensors). Change **one** thing.
5. Test. ([Harness evals](@harness-evals))

::: predict You find: 8 of 20 bad runs fail because the agent reads an outdated document. Prompt change or something else?
---
Something else. "Look out for outdated documents" does not help, because the document does not say that it is outdated. The search must sort it out or stamp the date on it. The transcript has shown that the fault lies with the **data**, not with the model. This happens surprisingly often.
:::

::: trap Transcripts contain secrets
Customer data, addresses, sometimes keys. So: only those who need it, delete after a fixed time, blacken fields when storing. And the "thoughts" that some models show are **not a reliable explanation** of why they did something. Trust what was done, more than what was said about it.
:::

::: exercise Read your own
Take any longer conversation of yours with an AI program. Read it as a stranger. Where would a better tool, a shorter result or a clearer sentence have saved a detour?
---
Most people find at least two places in ten minutes. If you use the same program daily, those two are worth writing down: in its project file, as a [note](@notes), or as a small script.
:::

::: quiz Which question helps most when an agent does something odd?
- [ ] "Why is the model so stupid?"
- [x] "What exactly was in front of it at this moment?"
- [ ] "Which model would do better?"
---
Only after this question do you know whether it was the model at all.
:::

::: recap
- Read complete runs: bad, good, expensive.
- See with the eyes of the model.
- Note slips, sort, count, change the largest pile.
- Protect the logs, and do not take thoughts for reasons.
:::
