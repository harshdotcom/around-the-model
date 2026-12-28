---
title: "Design: a coding agent for a team"
lead: "The task: \"Label a ticket with 'agent'. An hour later, there is a proposed change with green tests.\" This is the agent with the most tools, the best checks and the most dangerous rights."
---
## 1. Clarify

| Question | Answer |
|---|---|
| Who? | 80 developers, about 120 tickets per day |
| Which tickets? | Small bugs, tests, updates of libraries. Not: login, payment |
| Finished means? | A pull request. People merge, never the agent |
| Worst error? | Keys leak. Second worst: a bad change that looks good |

Why do agents work so well precisely here? Because programs have a built-in [checker](@evaluator-loop): it compiles or not, the tests pass or not. And because Git makes everything undoable.

## 2. The drawing

```sketch w=600 h=300 alt="Ticket goes to a queue. Per ticket there is a fresh sandbox with a copy of the code. The agent outside sends commands in. Tests run inside. A proxy lets only the package server through. The result is a branch and a pull request, which people check."
box(10,20,80,40,'ticket',{c:'soft',tc:'ink',size:17}); arrow([94,40],[120,40]); cells(124,20,['','',''],{cw:22,h:40,c:'own'}); arrow([194,40],[222,40]); box(226,14,130,54,'loop, outside',{c:'heap',fill:'heap',tc:'ink',size:18}); arrow([360,40],[400,40],{both:true}); box(404,18,100,46,'model',{c:'heap',tc:'ink',size:18}); box(150,110,280,120,'',{c:'ok',sw:3}); text(162,130,'fresh sandbox per ticket',{size:16,c:'ok'}); box(166,146,110,40,'code copy',{c:'own',tc:'ink',size:16}); box(296,146,118,40,'run tests',{c:'ok',fill:'ok',tc:'ink',size:16}); text(162,216,'no keys in here',{size:16,c:'mut'}); arrow([290,72],[290,106],{both:true}); box(470,146,110,40,'proxy',{c:'ref',fill:'ref',tc:'ink',size:17}); arrow([434,166],[466,166]); text(525,210,'only packages',{size:15,c:'soft',anchor:'middle'}); arrow([220,234],[220,262]); box(150,264,140,32,'pull request',{c:'own',fill:'own',tc:'ink',size:17}); arrow([294,280],[330,280]); text(336,286,'a person reads and merges',{size:17})
```

The loop runs **outside** the sandbox, together with the keys. Only commands go in, only text comes out. If a malicious package takes over the sandbox, it finds the code of one ticket and nothing else. ([What a sandbox is](@what-sandbox), [keys](@secret-proxy))

## 3. The path of a ticket

This is a [chain](@chaining) with an agent in the middle:

1. **Sort** (code and a small model): suitable? Does it touch forbidden folders? Is it described clearly enough? If not: ask back in the ticket.
2. **Prepare** (code): fresh sandbox, code, install packages, run tests **once before**. If they are red already, stop.
3. **Repeat the bug** (agent): first write a test that fails **because of** the bug.
4. **Repair** (agent): search, change, test. At most 60 steps.
5. **Check** (code): all tests, style, size of the change, forbidden files.
6. **Second look** (another call with a clean context): only ticket and change.
7. **Pull request** (code) with a short report.

Step 3 is the trick. A test that failed before and passes afterwards is evidence. "I have repaired it" is not.

```python run type
import subprocess, sys, pathlib

pathlib.Path("shop.py").write_text("def price(n, each):\n    return n * each if n < 10 else n * each * 0.9\n")
pathlib.Path("test_old.py").write_text("from shop import price\nassert price(2, 100) == 200\n")
new_test = "from shop import price\nassert price(10, 100) == 1000, 'discount only from 11 on'\n"
pathlib.Path("test_new.py").write_text(new_test)

def passes(file): return subprocess.run([sys.executable, "-B", file], capture_output=True).returncode == 0

def gate(change, files_changed, limit=5, forbidden=("payment/", ".github/")):
    before = passes("test_new.py")
    change()
    result = {"new test failed before": not before, "new test passes now": passes("test_new.py"),
              "old tests still pass": passes("test_old.py"), "small enough": len(files_changed) <= limit,
              "nothing forbidden": not any(f.startswith(forbidden) for f in files_changed),
              "test not touched": pathlib.Path("test_new.py").read_text() == new_test}
    for k, v in result.items(): print(f"{'ok ' if v else 'NO '} {k}")
    return all(result.values())

def repair():
    p = pathlib.Path("shop.py"); p.write_text(p.read_text().replace("n < 10", "n <= 10"))

print("pull request allowed:", gate(repair, ["shop.py", "test_new.py"]))
```

::: predict Why the check "test not touched"?
---
Because the easiest way to a green test is to change the test. Models do this sometimes, not out of malice: you said "make it green". The same goes for `assert True`, skipping a test, or treating exactly the test's input as a special case. ([Verification](@verification))
:::

## 4. Count

120 tickets, 25 minutes each, mostly between 9 and 18 o'clock: 120 × 25 / (9 × 60) = about **6 at the same time**, at the peak perhaps 15. That is small. The costs are decided by the steps:

::: hand What does a ticket cost?
40 steps, on average 45,000 tokens read, 95% of them from the cache at 0.20 dollars per million, the rest at 4 dollars. 400 tokens written per step at 20 dollars. (Example prices.)
---
Cache: 40 × 42,750 × 0.20 / 1M = 0.34. New: 40 × 2,250 × 4 / 1M = 0.36. Written: 40 × 400 × 20 / 1M = 0.32. Together about **1.02 dollars**. For 120 tickets a day about 120 dollars. If 55% are merged: 1.85 dollars per change that is used, plus the time for **reading**. This time is the real cost.
:::

## 5. The bottleneck moves

If agents write 66 changes a day, somebody has to read 66 changes. So:

- **Small** changes: at most 5 files, 200 lines.
- The report says: what was the cause, what was changed, which test shows it, what am I unsure about.
- Measure how long people need, and how much of it still exists after 30 days.
- A limit of open changes: if 10 are waiting, no new ones start.

## 6. What goes wrong

| Failure | Answer |
|---|---|
| A ticket from outside contains instructions | Only tickets from employees start the agent. The text is data |
| A package is malicious | Sandbox without keys, network only to the package server with a list |
| The agent changes the build pipeline to get more rights | `.github/` is forbidden, enforced on the server too |
| Two agents change the same place | One [branch](@shared-work) each, conflicts are solved by the second one from fresh |
| 60 steps are over | Hand over the notes, a person decides |

::: exercise Going further
"Agents should also merge small changes by themselves." When would you agree?
---
If all of this is true: only certain kinds (for example updates of libraries at the last digit), all tests green, a good share of the code covered by tests, a second look without objections, release in [stages](@rollout) with automatic return, and 200 such changes in a row that people merged without changing anything. Then: only this kind, not "small changes" in general.
:::

::: quiz Where does the loop with the keys run?
- [ ] In the sandbox, next to the code
- [x] Outside, and only commands go into the sandbox
- [ ] On the laptop of the developer
---
What runs in the sandbox may be hostile: every package, every test.
:::

::: recap
- A chain with an agent in the middle: sort, prepare, repair, check, propose.
- First a test that fails, then the repair.
- Loop and keys outside, code and tests inside.
- The bottleneck is reading. Keep changes small.
:::
