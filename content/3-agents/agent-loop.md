---
title: The loop
lead: All agents in the world, from a toy to a program that works for hours, have the same heart: ask, act, look, again. You can write it in fifteen lines.
---
## Three moves

1. The model reads everything so far and **proposes**: use a tool, or give the final answer.
2. Your code **does** it.
3. The result is **added** to what the model reads next.

Then again from the start.

```sketch w=600 h=250 alt="A circle: the model proposes, the code acts, the result is added to the notes, and the model reads again. A way out leads to the final answer."
box(40,90,130,60,'model\nproposes',{c:'heap',fill:'heap',tc:'ink',size:18}); box(270,20,130,60,'code\nacts',{c:'ref',fill:'ref',tc:'ink',size:18}); box(270,170,130,60,'result is\nadded',{c:'own',fill:'own',tc:'ink',size:18}); arrow([150,88],[266,52],{bend:-.12}); arrow([335,84],[335,166]); arrow([266,204],[150,154],{bend:-.12}); arrow([106,88],[106,40],{c:'ok'}); text(60,28,'final answer',{size:18,c:'ok'}); text(420,56,'look up, calculate,\nwrite a file ...',{size:16,c:'soft'}); text(420,206,'also errors!',{size:17,c:'mut'})
```

This pattern is often called **ReAct**, from "reason" and "act".

## Fifteen lines

The stand-in follows three simple rules instead of thinking. The loop around it is **real**: you could put a true model in, and nothing else would change.

```python run type toy
import re

prices = {"tea": 20, "coffee": 35}
tools = {
    "price": lambda item: prices.get(item, f"error: no item '{item}', there are {sorted(prices)}"),
    "calculate": lambda text: eval(text, {"__builtins__": {}}),        # only safe in this toy
}

def toy_model(notes):
    """A stand-in: decides from what is already in the notes."""
    known = dict(re.findall(r"price\((\w+)\) -> (\d+)", "\n".join(notes)))
    for item in ["tea", "coffee"]:
        if item not in known:
            return {"tool": "price", "input": item}
    if "calculate" not in "\n".join(notes):
        return {"tool": "calculate", "input": f"3 * {known['tea']} + 2 * {known['coffee']}"}
    return {"answer": f"Together {notes[-1].split('-> ')[1]} rupees."}

def agent(task, model, limit=8):
    notes = [f"task: {task}"]
    for step in range(limit):
        move = model(notes)
        if "answer" in move:
            return move["answer"], notes
        result = tools[move["tool"]](move["input"])
        notes.append(f"{move['tool']}({move['input']}) -> {result}")
    return "stopped: too many steps", notes

answer, notes = agent("What do 3 teas and 2 coffees cost?", toy_model)
print("\n".join(notes)); print("answer:", answer)
```

Look at the function `agent`. That is all. Everything else in this part and the next is an answer to the question: **what can go wrong at each of these lines?**

::: predict Remove `limit=8` and write `while True`. When is that a problem?
---
When the model never says "answer": because a tool always returns an error, because two tools send it back and forth, or because it cannot do the task and does not admit it. Then it runs until somebody sees the bill. The limit is the most important line of the program. ([Stopping](@stopping))
:::

## Errors are information

In the toy, `price("milk")` does not crash. It returns: "error: no item 'milk', there are ['coffee', 'tea']". The model reads this and can correct itself. If your code simply breaks off, the agent learns nothing.

::: idea A tool never throws, it tells
Every tool returns text that the model can use: what went wrong, and **what would be possible instead**.
:::

## What the real thing looks like

With real models, the notes are a list of **messages** with roles: the task from the user, a tool call from the assistant, the result from the tool. And the tools are described with a [schema](@structured-output). You do not have to build this by hand: there are finished loops, from small helpers in the vendors' libraries to complete frameworks. The [numbers sheet](@numbers) lists them with their versions. But everybody who uses one should have written the fifteen lines once. Otherwise you cannot find the mistake when it stands still.

::: exercise A third drink
Ask for "1 milk" in the toy: change `["tea", "coffee"]` in the stand-in to include "milk". What happens and why? How would a real model behave?
---
The tool returns an error text, the stand-in's search finds no number for milk and asks again, until the limit stops it. It has no rule for errors. A real model would usually read "there are coffee and tea" and tell the user that there is no milk. But real models too sometimes repeat the same call. So recognise it: **the same call three times** means stop.
:::

::: quiz What does the model do in the loop?
- [ ] It runs the tools
- [x] It proposes the next step, and the code runs it
- [ ] It decides when the program is started
---
The model only ever produces text. Everything that really happens, happens in your code. This is why you have control.
:::

::: recap
- Propose, act, add, again.
- The model writes, your code acts.
- Errors go back as useful text.
- A limit for the number of steps belongs in the first version.
:::
