---
title: The order in the context
lead: The same text in another order costs ten times as much and works worse. Two rules decide where everything belongs.
---
## Two rules that pull in opposite directions

1. **The cache reads from the front.** What is always the same belongs at the front. One changed character makes everything behind it expensive. ([Caching](@caching))
2. **Attention likes the edges.** What matters now belongs at the end, close to the answer.

Together they give an order from **solid to fresh**:

```sketch w=600 h=210 alt="A column from top to bottom: rules, tools, project instructions, history, then at the end reminder and current question. The upper part is stable and cached, the lower one is fresh."
[['rules for everything','ref',30],['tool cards, always in the same order','ref',30],['instructions of the project','own',30],['history: only append','heap',44],['where we are now, open points','ok',28]].reduce((y,[t,c,h])=>{box(120,y,330,h,t,{c,fill:c,tc:'ink',size:16.5}); return y+h+4},14); arrow([96,16],[96,196],{c:'soft'}); text(14,34,'solid',{size:17,c:'soft'}); text(14,192,'fresh',{size:17,c:'soft'}); text(464,60,'from the cache:',{size:16,c:'ok'}); text(464,82,'a tenth of the',{size:16,c:'ok'}); text(464,104,'price',{size:16,c:'ok'}); text(464,186,'new each time',{size:16,c:'mut'})
```

## Find the cache killers

```python run type
import json, datetime, random

def build(step, style):
    tools = ["search", "open", "write", "test"]
    if style == "careless":
        random.Random(step).shuffle(tools)                                   # order from a set or a dictionary
        head = f"Now: {datetime.datetime(2026, 12, 28, 10, 0, step)}. You help in the shop."
    else:
        head = "You help in the shop."
    text = head + json.dumps(tools) + "".join(f"[result {i}: {'x' * 300}]" for i in range(step))
    if style == "careful":
        text += "\nNow: 10:00. Next: test."                                   # fresh things at the end
    return text

def same_start(a, b):
    n = 0
    for x, y in zip(a, b):
        if x != y: break
        n += 1
    return n

for style in ["careless", "careful"]:
    before = after = 0
    for step in range(1, 21):
        a, b = build(step, style), build(step + 1, style)
        before += same_start(a, b); after += len(b)
    print(f"{style:<9} {before / after:.0%} of the text could come from the cache")
```

The seconds at the top of the prompt ruin everything. This is the most frequent mistake of all, and nothing tells you about it: the answers are the same, only the bill is different.

**Only append.** Never change something in the middle of the history. Not even to "correct" it. If a tool must not be used for a while, do not remove its card (that is far at the front), but refuse it in code, or say so at the end.

## Repeat the goal

After 40 steps, the task lies far away at the top. Manus lets its agent **rewrite a to-do list** at the end again and again. The list comes back into fresh memory with each round. ([Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)) [[reported]]

```python run type
def reminder(goal, tasks, rules_now):
    done = [t for t, ok in tasks if ok]; rest = [t for t, ok in tasks if not ok]
    return f"""<status>
Goal: {goal}
Done: {len(done)} of {len(tasks)}. Next: {rest[0] if rest else 'final check'}
Still open: {', '.join(rest) or 'nothing'}
Important right now: {rules_now}
</status>"""

print(reminder("The page for returns works in Hindi", [("translate texts", True), ("change the date format", False), ("run tests", False)],
               "do not touch the payment page"))
```

It costs 60 tokens and works better than any capital letters at the top.

::: predict Should the error messages of failed attempts be removed, so that the history looks clean?
---
Rather not immediately. The model sees: "This did not work", and tries something else. If you delete the error, it likes to make the same mistake again. Only when the problem has been solved can the **details** go. "Tried X, failed because of Y" stays in one line.
:::

::: exercise Put in order
(a) name of the user, (b) question, (c) company rules, (d) five documents found for this question, (e) examples of good answers, (f) today's date.
---
c, e, a, d, f, b. Rules and examples are the same for everybody. The name is the same for this user, so it can still be cached for the conversation. Documents, date and question are new. The question last.
:::

::: quiz Your cache suddenly has 3% hits instead of 90%. Where do you look first?
- [ ] At the model provider
- [x] At the beginning of the prompt: what has changed there since the last release?
- [ ] At the length of the answers
---
Compare the text of two calls one after the other, character by character. The first difference is the culprit.
:::

::: recap
- From solid to fresh. No time at the front.
- Tools always in the same order, history only appended.
- Goal and open points in a short reminder at the end.
- Measure the hit rate and raise an alarm when it falls.
:::
