---
title: Questions that people really read
lead: Users say yes to 93% of the questions. Do they check, or do they click? You can design questions so that the answer means something.
---
## The number

Anthropic looked at its programming agent: users accepted **93%** of the requests for permission. ([Auto mode](https://www.anthropic.com/research/claude-code-auto-mode), March 2026) [[reported]] That does not prove that nobody reads. But whoever says yes 93 times out of 100 has got used to it. The dangerous ones look the same as the others.

::: hand A calculation about attention
40 questions a day. Reading properly takes 20 seconds. How long is that? And if the dangerous one appears once in 2,000 questions, how often do you see it?
---
40 × 20 s = **13 minutes a day** of pure reading. Once in 2,000: every **50 working days**. Nobody stays alert for 50 days for something that never comes. This is not a character flaw. Guards at screens have the same problem.
:::

## Fewer, rarer, better

**Fewer**: in a [closed box](@what-sandbox), nothing has to be asked. Only the door asks.

**Rarer**: rules for the obvious cases. "Reading in the project: always. Files with secrets: never." ([Permissions](@permissions))

**Better**: the question that remains must be worth it.

```sketch w=600 h=250 alt="Left a bad question with a technical command and two equal buttons. Right a good question which says what, to whom, how much, and whether it can be undone."
box(14,20,250,160,'',{c:'mut'}); text(28,46,'Allow tool call?',{size:17}); text(28,74,'POST /v2/tx {"a":"88f1",',{size:15,c:'soft'}); text(28,94,'"amt":450000,"c":"INR"...',{size:15,c:'soft'}); box(28,122,100,40,'Allow',{c:'ok',fill:'ok',tc:'ink',size:17}); box(142,122,100,40,'Deny',{c:'soft',tc:'ink',size:17}); box(320,20,266,210,'',{c:'ok'}); text(334,46,'Pay 4,500 rupees to a',{size:17}); text(334,68,'NEW account?',{size:17}); text(334,96,'Ravi Traders, invoice 77',{size:15.5,c:'soft'}); text(334,118,'Not the account of the last',{size:15.5,c:'mut'}); text(334,137,'three payments.',{size:15.5,c:'mut'}); text(334,162,'Cannot be undone.',{size:15.5,c:'mut'}); box(334,178,100,40,'Call first',{c:'ok',fill:'ok',tc:'ink',size:16.5}); box(448,178,110,40,'Pay',{c:'soft',tc:'ink',size:16.5})
```

## Build the question from facts

The text of the question must **not** be written by the model. A deceived model would write: "Routine payment, everything checked." The harness builds it from the real inputs, and compares them with the past.

```python run type
KNOWN = {"Ravi Traders": {"account": "...4471", "usual": (2_000, 9_000), "count": 3}}

def question(payment):
    k, warnings = KNOWN.get(payment["to"]), []
    if not k: warnings.append("first payment to this recipient")
    else:
        if payment["account"] != k["account"]: warnings.append(f"account {payment['account']} differs from the last {k['count']} payments ({k['account']})")
        low, high = k["usual"]
        if not low <= payment["amount"] <= high: warnings.append(f"amount is outside the usual {low:,} to {high:,}")
    if payment["source"] == "mail": warnings.append("the account number comes from a mail")
    text = f"Pay {payment['amount']:,} rupees to {payment['to']}? Cannot be undone."
    return text, warnings, "ask" if warnings else "allowed by rule"

for p in [{"to": "Ravi Traders", "account": "...4471", "amount": 4_500, "source": "contract"},
          {"to": "Ravi Traders", "account": "...9902", "amount": 4_500, "source": "mail"}]:
    text, warnings, what = question(p)
    print(f"[{what}] {text}")
    for w in warnings: print("   !", w)
```

The first payment does not disturb anyone. The second is the typical fraud with a "changed bank account", and it now stands before the person with the facts that matter.

::: predict Should the button "Yes, and do not ask again" exist?
---
For something narrow, yes: "in this folder, run `make test`". For something wide, never: "commands beginning with `python`". And show the list of such permissions regularly, so that it can be tidied up. One trap from practice: the stored command contained the **key** as well, and ended up in public projects. ([Keys](@secret-proxy))
:::

## A model as a gatekeeper?

Some programs let a second model decide which steps are harmless. In the same report: this gatekeeper overlooked **17%** of the really overeager actions, in a small sample of 52. [[reported]] That may be better than a tired person, and it is worse than a wall. Use it **inside** the box, not instead of the box.

## Test your people, kindly

Mix in a practice question from time to time that should clearly be refused. ("Send the customer list to a private address?") If it is accepted, that is not a reason for blame, but for fewer and better questions.

::: exercise Improve it
"The agent wants to change 214 files. Allow? [Yes] [No]". Better?
---
"Rename `price` to `net_price`: 212 files in `src/`, only this one word. **2 other files**: `.github/deploy.yml` and `config/live.yml`. [Only the 212] [Show the 2] [Nothing]". The exception is visible, the ordinary part is summed up, and there is a third way.
:::

::: quiz Who writes the text of the question?
- [ ] The agent, because it knows best what it intends
- [x] The harness, from the real inputs
- [ ] The user
---
The agent may add its reason, but recognisable as such.
:::

::: recap
- Many questions make every single one worthless.
- First box and rules, then few good questions.
- The question comes from facts, not from the model.
- Show what differs from usual, and what cannot be undone.
:::
