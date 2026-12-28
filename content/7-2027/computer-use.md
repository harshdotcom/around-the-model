---
title: Agents at the screen
lead: Some agents look at the screen, move the mouse and type. It works with every program in the world. That is both their strength and their problem.
---
## The loop

```sketch w=600 h=140 alt="Loop: take a picture, model decides on a click, code clicks, wait, picture again."
flow(14,30,[['picture of\nthe screen','own'],['model: "click\nat 412, 230"','heap'],['code clicks','ref'],['wait, check','ok']],{gap:26,bh:58,size:16.5}); arrow([540,92],[70,92],{bend:-.12,c:'soft'}); text(300,134,'again, 20 to 200 times',{size:16.5,c:'soft',anchor:'middle'})
```

It is the same [agent loop](@agent-loop) as always. Only the tools are called `click`, `type` and `scroll`, and the results are pictures.

## Why it is the last resort

Compare for one task, "enter 1 address in the customer program":

```python run type
ways = {   # steps, seconds and input tokens per step, chance of success per step: assumptions for comparison
    "own interface (API)": (1, 0.3, 0, 0.9995), "tool with a model": (2, 3, 2_000, 0.995), "clicking at the screen": (18, 5, 9_000, 0.985)}
for name, (steps, sec, tokens, p) in ways.items():
    print(f"{name:<26}{steps * sec:>6.1f} s   {steps * tokens * 2 / 1e6 * 100:>6.2f} cents   succeeds {p ** steps:.1%}")
```

A click hits the wrong place, a window opens in front, the page loads slowly. Each step is a small risk, and there are many steps. So the order is: **interface, then file, then command line, then screen.**

The screen is right if there is nothing else: old programs, forms of authorities, testing your **own** user interface.

## State at the end of 2026

- A new collection of tasks, OSWorld 2.0, contains 108 long ones; a person needs about 1.6 hours for each. The best model reached **78% of the partial points**. ([Ranking list](https://yutori.com/leaderboards/osworld-2.md), September 2026, run by a seller) [[reported]] According to Epoch, the share of tasks solved **completely** is still low, even for the best. ([Epoch](https://epoch.ai/benchmarks/osworld-2)) [[documented]]
- In December, a new version by OpenAI became 17 times faster, but only "similarly" accurate. Of 24 weak points that testers found, 6 were still there after the repairs. ([Report](https://www.rdworldonline.com/openai-skydive-computer-use-arc-agi-captcha/)) [[reported]]

Speed is currently growing faster than reliability. That is a dangerous mixture: it makes mistakes faster as well. [[assessed]]

::: hand Partial points
A task has 27 checkpoints. An agent reaches 21 of them. How many percent of partial points is that? Is the holiday booked?
---
21 / 27 = **78%**. And no: if the last six are "paid" and "confirmation received", nothing is booked at all. For you, only finished counts. Partial points show researchers that things are improving.
:::

## Making it safer

1. **Its own machine**, not your computer. A [virtual one](@isolation-ladder), empty, without your passwords.
2. **Its own account** in the program, with small rights.
3. **Allowed sites only.** Every page can contain [text that gives orders](@injection), even in pictures.
4. **Stop before the point of no return**: send, pay, delete, publish.
5. **Check with something else**: not "does the screen say saved?", but is it in the **database**?

```python run type
STOP = ("send", "pay", "delete", "publish", "confirm", "order")
ALLOWED = ("crm.kaveri.example", "docs.kaveri.example")
def gate(action, target, host):
    if host not in ALLOWED: return "blocked: page not allowed"
    if action == "click" and any(w in target.lower() for w in STOP): return "ask a person"
    if action == "type" and "password" in target.lower(): return "blocked: a person types passwords"
    return "ok"
for a in [("click", "Next", "crm.kaveri.example"), ("click", "Delete customer", "crm.kaveri.example"), ("type", "Password", "crm.kaveri.example"), ("click", "Free prize", "ads.example.com")]:
    print(f"{a[0]:<6}{a[1]:<17}{gate(*a)}")
```

This list is a net with holes: a button can be called "OK", or be just a picture. So it is a **supplement** to points 1 to 3, not a replacement.

::: predict Your own program has no interface, so your agent clicks in it. What is the better solution?
---
Build the interface. If the program is yours, a day of work on a small function `update_address(id, text)` replaces thousands of uncertain clicks. Clicking is for **other people's** programs. For your own, it is a sign that something is missing.
:::

::: exercise Where is it worth it?
Name three tasks in your surroundings for which there is really no interface. How often per week do they occur?
---
Often forms on portals of authorities or suppliers. If it occurs twice a week, do it yourself. If 200 times: first ask whether there is a file import. Only then the agent at the screen, with a person who looks at the last page. And look at the terms of use: some portals forbid automatic operation.
:::

::: quiz Which check is best after "address changed" at the screen?
- [ ] The agent says that it worked
- [ ] The page shows a green tick
- [x] A separate query of the database or the interface shows the new address
---
Check by a different way from the one that acted.
:::

::: recap
- The same loop, with pictures and clicks.
- Interface, file, command line, only then the screen.
- Partial points are not finished tasks.
- Own machine, own account, allowed pages, stop before the irreversible.
:::
