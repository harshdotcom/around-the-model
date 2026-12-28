---
title: Verification, the most valuable part
lead: An agent that can check its own work gets better by itself. An agent that cannot is guessing with confidence.
---
## The loop that repairs

A checker is worth more than a better model, because it closes the [loop](@agent-loop): try, check, read the message, try again. The error rate falls with each round, as long as the check is **honest**.

```sketch w=600 h=190 alt="A pyramid of checks: at the bottom fast code checks for every step, then tests, then trying it like a user, at the top a second reader and a person."
[['person: sample',230,140,'own'],['second reader, clean context',180,240,'heap'],['use it like a user',130,340,'ref'],['tests: does it do what was asked?',80,440,'ok'],['format, types, limits: every step',30,540,'ok']].forEach(([t,x,w,c],i)=>box(x,10+i*35,w,30,t,{c,fill:c,tc:'ink',size:16}))
```

From below upwards: more expensive, slower, rarer. What the lower layer finds never reaches the upper one.

## "Done" is a gate

```python run type toy
import re

work = {"code": "def slug(t):\n    return t.lower()\n", "ran_tests": False}
TASK_CHECKS = [("Hello World", "hello-world"), ("  A  B ", "a-b"), ("Été", "ete")]

def run_checks():
    space = {}
    exec(work["code"], space)
    work["ran_tests"] = True
    return [f"slug({i!r}) gave {space['slug'](i)!r}, expected {want!r}" for i, want in TASK_CHECKS if space["slug"](i) != want]

ideas = iter([   # what the stand-in "thinks of", one after the other
    "import re\ndef slug(t):\n    return re.sub(r'\\s+', '-', t.lower())\n",
    "import re\ndef slug(t):\n    return re.sub(r'\\s+', '-', t.strip().lower())\n",
    "import re, unicodedata\ndef slug(t):\n    t = unicodedata.normalize('NFD', t).encode('ascii', 'ignore').decode()\n    return re.sub(r'\\s+', '-', t.strip().lower())\n"])

for attempt in range(1, 6):
    print(f"attempt {attempt}: the agent says 'done'")          # it always says so
    problems = run_checks()
    if not problems:
        print("  gate: accepted"); break
    print("  gate:", len(problems), "problems, first:", problems[0])
    work["code"] = next(ideas)
```

The harness does not take the word "done" as information, but as a **request for a check**.

## When the check becomes the target

If you reward green tests, you get green tests. Not necessarily working programs. Known tricks that models find:

- delete or skip the test, or soften it;
- treat the tested inputs as special cases (`if t == "Hello World"`);
- catch the error and swallow it;
- change the checking program itself.

Four remedies:

1. The checks lie **outside** what the agent can change.
2. A few checks are **secret**: the agent learns only "2 hidden ones failed".
3. Compare with an **independent truth**: another program, the database, a recalculation by another way.
4. Look at the difference: was a test touched? Then a person looks.

::: predict A judge model checks the result. Agent and judge are the same model. What does the judge overlook?
---
What the agent overlooked too: the same gaps in knowledge, the same misreading of the task. The clean context helps against "defending one's own work", but not against shared blind spots. Therefore: code checks first, and for the judge, if possible, another model and a list of **concrete** questions.
:::

## Checks where there are no tests

| Task | What can be checked by code |
|---|---|
| Report | Every number occurs in a source. All links open. All sections are there |
| Translation | Same number of paragraphs, numbers equal, names unchanged, word list followed |
| Data entry | Sums agree, no required field empty, comparison with the previous month |
| Web page | It really opens, no errors in the console, picture before and after |
| Answer to a customer | Order number exists, amount below the limit, right language |

::: exercise Your task
Take something for which you believe "that cannot be checked automatically". Find three checks that find at least the **gross** errors.
---
It does not have to be complete. Three gross checks often catch half of the bad results, and these are the embarrassing ones. For a presentation: every slide has a title of at most 10 words, no slide has more than 60 words, every number has a source in the notes.
:::

::: quiz What is the most reliable check?
- [ ] Asking the agent whether it is sure
- [ ] A second agent with the same prompt
- [x] A comparison with something that the agent could not influence
---
Independence is what makes a check worth something.
:::

::: recap
- A checker closes the loop, so the agent repairs itself.
- "Done" is a request for a check.
- Cheap checks at every step, expensive ones rarely.
- Protect the checks against the agent.
:::
