---
title: "Project: build a small harness"
lead: Now you put everything together. A harness of about 140 lines with loop, gate, budget, shortened results, log, restart and an honest end. With tests, and without a paid key.
---
## What you will have at the end

A program that carries out a task in a folder: read files, change them, run tests. It works with the stand-in that comes with it, and with any model that speaks the common chat interface.

```sketch w=600 h=250 alt="The parts of the project: a loop in the middle, which asks the model, sends calls through the gate to the tools, sends results through the postman, writes everything into the log and lets done pass only after a check."
box(230,86,140,56,'loop + budget',{c:'ref',fill:'ref',tc:'ink',size:18}); box(20,86,120,56,'model',{c:'heap',fill:'heap',tc:'ink'}); arrow([144,114],[226,114],{both:true}); box(450,20,130,46,'gate',{c:'ok',fill:'ok',tc:'ink',size:18}); box(450,100,130,46,'tools',{c:'ref',tc:'ink',size:18}); box(450,180,130,46,'postman',{c:'ref',tc:'ink',size:18}); arrow([374,100],[446,48]); arrow([515,70],[515,96],{c:'ok'}); arrow([515,150],[515,176]); arrow([446,198],[350,146]); box(230,190,140,42,'log on disk',{c:'own',fill:'own',tc:'ink',size:18}); arrow([290,146],[290,186],{c:'own'}); box(230,14,140,42,'check "done"',{c:'ok',fill:'ok',tc:'ink',size:17}); arrow([300,82],[300,60],{c:'ok'})
```

Make a folder `harness` for it. All files stand in full at the end of this page, so you can copy them. But first go through them in six steps.

## Step 1: tools and gate

```python plain src=harness/harness.py region=gate
```

Note: `safe` resolves the real path **before** it checks. And at the end stands "no".

## Step 2: the postman

```python plain src=harness/harness.py region=postman
```

## Step 3: log and loop

```python plain src=harness/harness.py region=loop
```

Look for these ideas in the code. You know them all:

- The event is **written first**, then used. ([State](@agent-state))
- At the start, the log is read. If the program was switched off, it goes on. ([Durable work](@durable))
- "Done" is only a wish. `check` decides. ([Verification](@verification))
- The same call for the third time gets a hint, the budget an early warning. ([Stopping](@stopping))

## Step 4: run it

```python run use=harness
import pathlib
from harness import Harness, shop_check
from scripted import repair_model

p = pathlib.Path("work"); p.mkdir()
(p / "shop.py").write_text("def price(n, each):\n    return n * each if n < 10 else n * each * 0.9\n")
(p / "secret.env").write_text("KEY=abc")

h = Harness(folder=p, model=repair_model, check=shop_check, max_steps=20)
print(h.run("The discount must start at 11 pieces, not at 10. Repair shop.py."))
for e in h.events: print(f"{e['kind']:<8}{str(e.get('tool') or '')[:12]:<12}{str(e['text'])[:90]!r}")
```

The model here is a **script** that plays typical behaviour, mistakes included: it wants to read a secret file, claims too early to be done, and then repairs it. The harness around it is real.

## Step 5: test the harness

The tests of a harness need no model. They play a **bad** model and see whether the harness holds.

```python plain src=harness/test_harness.py region=tests
```

Run them yourself:

```sh plain
cd harness
{{python}} test_harness.py
```

## Step 6: a real model

If you have Ollama from [Run it locally](@run-local), take `http_model` from the project:

```sh plain
{{python}} run_real.py --url http://localhost:11434/v1 --model YOUR_MODEL --folder work "Repair shop.py: discount from 11 pieces on"
```

The connection was tested here only against a tiny test server that answers in the same format, not with a true model. A small model will need several attempts. **Read the log afterwards**: that is the actual exercise.

## The files

::: deep harness.py
```python plain src=harness/harness.py
```
:::

::: deep scripted.py, run_real.py and test_harness.py
```python plain src=harness/scripted.py
```

```python plain src=harness/run_real.py
```

```python plain src=harness/test_harness.py
```
:::

::: trap No sandbox yet
The harness limits **file paths**. But the tool `run_test` starts a program that the agent could have changed. This program can do whatever you can do. So use it only in a folder without anything valuable. In [part 5](@project-box) you build the box around it.
:::

::: exercise Extend it
Choose one: (a) a tool `undo` that takes back the last change. (b) A command `--report` that prints from the log: steps, tokens, refused calls, repeated calls. (c) A hint after three equal errors, as in [Recovery](@recovery). First write a test that fails.
---
For (a): in `write_file`, store the old content in the event. `undo` looks for the last `write_file` event that has not been undone and writes the old content back, again as an event. The test: write twice, undo twice, content as at the beginning, and a third `undo` says "nothing to undo".
:::

::: quiz Why do the tests of the harness use a bad model on purpose?
- [ ] Because good ones are too expensive
- [x] Because the harness must hold exactly when the model does something wrong
- [ ] Because tests must fail
---
With a well-behaved model, every harness looks good.
:::

::: recap
- Loop, gate, postman, log, check: about 140 lines.
- The log makes restarts and explanations possible.
- Test the harness with a bad model.
- It limits, but it is not yet a sandbox.
:::
