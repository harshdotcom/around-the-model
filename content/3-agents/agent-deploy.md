---
title: Deploying agents is different
lead: A website is deployed in a minute and answers the next request with the new version. An agent may be in the middle of a four-hour task. Seven differences and what follows from them.
---
## Side by side

| | Website | Chat with a model | Agent |
|---|---|---|---|
| Duration | 0.2 s | 10 s | Minutes to days |
| Same input, same result? | Yes | Roughly | Different path each time |
| Can do harm by | Showing something wrong | Saying something wrong | **Doing** something wrong |
| State | In the database | In the conversation | In the middle of the work |
| Cost per request | Fractions of a cent | Cents | Cents to hundreds of dollars |
| Needs | A server | + model | + sandbox, keys, permissions |
| Is it healthy? | Error rate | + quality | + results, costs, stopped runs |

## Seven consequences

1. **A run finishes with the version it began with.** Prompt, tools, model, all fixed.
2. **Old and new run side by side** until the last old run has finished.
3. **A release is a bundle**: code, prompt, tool cards, model version, permissions, sandbox image. ([Versions](@versions))
4. **Testing before means running in a fake world**, with pretended tools.
5. **Give rights in stages**, not only traffic.
6. **Every run has a budget**, and the whole system too.
7. **Rolling back does not undo what was done.** You need a list of actions.

```python run type
releases = {"v7": {"prompt": "p12", "model": "m-2026-10", "tools": {"find_order", "refund"}},
            "v8": {"prompt": "p13", "model": "m-2026-12", "tools": {"find_order", "refund_propose"}}}
runs, current = {}, "v7"

def start(run): runs[run] = {"release": current, "step": 0}
def step(run, tool):
    r = runs[run]; allowed = releases[r["release"]]["tools"]      # the rights of ITS release, not of the newest
    r["step"] += 1
    return f"{run} ({r['release']}) {tool}: {'ok' if tool in allowed else 'does not exist in this release'}"

start("run-1"); print(step("run-1", "find_order"))
current = "v8"                                                      # new release goes out
start("run-2")
print(step("run-1", "refund")); print(step("run-2", "refund"))
still_on = sorted({r["release"] for r in runs.values()})
print("releases still needed:", still_on, "-> v7 must not be removed yet")
```

Without this rule, run-1 would suddenly find in the middle of its work that its tool has disappeared.

## Testing in a pretended world

For a chat model, [shadow traffic](@rollout) is easy: let the new one answer too and throw the answer away. An agent **acts**. So in the shadow, all changing tools are replaced: they check the input, write down what they **would have done**, and return a believable answer.

```python run type
would_have = []
def shadow(tool, changes):
    def run(**inputs):
        if not changes: return tool(**inputs)
        would_have.append((tool.__name__, inputs))
        return "ok (pretended)"
    return run

def find_order(number): return {"number": number, "paid": 450}
def refund(number, amount): raise SystemExit("REAL MONEY!")

tools = {"find_order": shadow(find_order, False), "refund": shadow(refund, True)}
order = tools["find_order"](number=1723)
print(tools["refund"](number=1723, amount=order["paid"]))
print("would have done:", would_have)
```

Then compare: what did the old one (or the person) really do, and what would the new one have done?

## Rights in stages

```sketch w=600 h=180 alt="Four stairs: only reads, proposes and a person confirms, acts alone within small limits, acts alone within larger limits."
[['reads only',20,130,'ok'],['proposes,\na person\nsays yes',160,86,'ref'],['acts alone,\nsmall limits',310,60,'own'],['larger\nlimits',460,25,'mut']].forEach(([t,x,y,c])=>box(x,y,124,170-y,t,{c,fill:c,tc:'ink',size:16.5})); text(20,26,'the next stage only with evidence',{size:17,c:'soft'}); arrow([290,20],[440,20],{c:'soft'})
```

For each stage, fix **beforehand** which number allows the next one. For example: "500 proposals, of which people changed fewer than 2%, no serious error." And what leads back: "one serious error."

::: predict You find out that v8 has paid 212 refunds too many since yesterday. You go back to v7. Done?
---
No. The 212 payments are still there. For each release you must be able to ask: **which actions were done by v8, in which case, when, with whose permission?** Then people can decide what to correct. An agent system without a searchable list of actions should not be allowed to change anything.
:::

::: exercise Your release plan
An agent that answers appointment requests for a doctor's practice. Write four stages with a number each.
---
1. Shadow for two weeks: it proposes, only the team sees it. Next if 95% equal what the reception did, over 300 cases. 2. Drafts: reception sends with one click. Next if fewer than 3% are changed, over 500 cases. 3. Books simple follow-up appointments alone. Everything with symptoms goes to people. 4. Also moves and cancels. Back to stage 2 at any time if one urgent case was not recognised.
:::

::: quiz An agent is working on a long task when you release a new version. What should happen?
- [ ] It changes to the new version immediately
- [x] It finishes with the old one, new tasks start with the new one
- [ ] It is broken off
---
Exception: a security hole. Then stop the old runs in an orderly way and report where they stood.
:::

::: recap
- Runs finish with their own release. Releases are bundles.
- Shadow with pretended tools.
- Rights grow in stages, with numbers fixed beforehand.
- Rolling back needs a list of actions.
:::
