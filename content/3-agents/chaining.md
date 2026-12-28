---
title: "Pattern: the chain"
lead: Break the task into fixed steps and put a check between them. Boring, cheap, easy to repair, and right more often than anything else.
---
## When one call does too much

"Read this complaint, find the order, check the rules, write a friendly answer in Hindi, not more than 100 words." One prompt with five jobs. Each works well alone. Together, something is always forgotten.

A **chain** does one after the other. The output of one is the input of the next.

```sketch w=600 h=170 alt="Three model steps in a row with a green check after each. If a check fails, the work goes back one step or out to a person."
[['extract',10],['decide',210],['write',410]].forEach(([t,x],i)=>{box(x,40,96,54,t,{c:i==1?'ref':'heap',fill:i==1?'ref':'heap',tc:'ink'}); arrow([x+100,67],[x+124,67]); shape('ellipse',[x+146,67,38,38],{c:'ok',fill:'ok'}); tick(x+146,66,8); if(i<2) arrow([x+168,67],[x+196,67])}); arrow([356,90],[356,130],{c:'mut'}); text(300,154,'not ok: once again, or to a person',{size:17,c:'mut'})
```

```python run type toy
import re

def extract(mail):                                      # step 1 would be a small model
    m = re.search(r"\b(\d{4})\b", mail)
    return {"order": int(m.group(1)) if m else None, "wish": "money back" if "money" in mail else "unknown"}

def decide(facts, orders):                              # step 2 is ordinary code
    days = orders[facts["order"]]
    return "refund" if days <= 30 else "voucher"

def write(decision):                                    # step 3 would be a model again
    return {"refund": "We are sending your money back today.", "voucher": "The 30 days are over. We offer you a voucher."}[decision]

def chain(mail, orders):
    facts = extract(mail)
    if facts["order"] not in orders:                    # check after step 1
        return "PERSON: order number missing or unknown"
    decision = decide(facts, orders)
    text = write(decision)
    if ("money" in text) != (decision == "refund"):     # check after step 3: does the text fit the decision?
        return "PERSON: text does not fit the decision"
    return text

orders = {1723: 12, 1650: 45}
for mail in ["Please give me my money back for 1723", "Order 1650, I want my money", "I am very disappointed!"]:
    print(chain(mail, orders))
```

The most important step in this chain is not done by a model at all.

## Why chains are good

- **Each step can be tested alone.** If the end result is wrong, you see in which step.
- **Each step has its own size.** Small model to extract, large one to write.
- **Checks cost little** and stop errors early.
- **Short contexts.** Step 3 does not need the complaint, only the decision.

::: hand Checks multiply
Three steps, each right in 90% of the cases. Without checks: 0.9³ = 73%. Now a check after each step notices 80% of the errors, and one repetition succeeds in 90%. How good is one step now?
---
Right at once: 0.90. Wrong and noticed: 0.10 × 0.80 = 0.08, of which 0.9 are repaired: 0.072. Together **0.972**. Three steps: 0.972³ = **92%**. From 73 to 92, without a better model.
:::

```python run
def step(right, noticed, repaired=0.9): return right + (1 - right) * noticed * repaired
for noticed in [0, 0.5, 0.8, 1.0]:
    print(f"checks notice {noticed:.0%}: three steps are right in {step(0.9, noticed) ** 3:.0%}")
```

## When it fails

- **The way depends on the content.** If step 2 sometimes needs step 1 again, and sometimes a step 2b, the chain becomes a thicket of exceptions. Then it is time for a [single loop](@agent-loop).
- **The telephone game.** What step 1 does not write down is lost for step 3. If the customer mentions "a present for my mother" and the extraction has no field for it, the answer will be cold. Pass on the original as well if tone matters.
- **Time.** Five steps of 3 seconds are 15 seconds.

::: predict One step in your chain "summarises the text so that the next step has less to read". What do you risk?
---
Precisely the detail that would have been important later. Summaries are the most frequent place where chains lose something. Better: extract **certain fields** and keep a reference to the original.
:::

::: exercise Break it down
"Make a five-question quiz from this chapter for 14-year-olds, with answers, and check that the answers are right." Design a chain with checks.
---
1. Extract 10 facts with their place in the text (check: does the quoted passage exist, word for word?). 2. Choose five that belong to different sections (code). 3. Write one question per fact (small model, five times at the same time). 4. Let a second model answer the questions **with the text only**. Check: does its answer match? If not, throw the question away and take the next fact. 5. Adapt the language.
:::

::: quiz Where do you put a check?
- [ ] Only at the end
- [x] After each step whose error would be expensive later
- [ ] Before the first step
---
The earlier an error is found, the less work is built on it.
:::

::: recap
- Fixed steps, output becomes input, checks between.
- Some steps are better done by ordinary code.
- Good checks turn 73% into 92%.
- If you need many exceptions, the chain is the wrong pattern.
:::
