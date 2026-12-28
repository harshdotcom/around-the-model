---
title: Proving that it can be trusted
lead: "In 2027, \"our agent is safe\" will no longer be enough. Customers, auditors and insurers will ask: how do you know?"
---
## Who is asking?

- **Insurers.** Since January 2026 there have been standard clauses with which insurers can **exclude** damage by generative AI from ordinary liability insurance. Several have used them. At the same time, some sell special cover. ([Insurance Journal](https://www.insurancejournal.com/magazines/mag-features/2026/12/07/894423.htm), December 2026) [[documented]] So look into your policy.
- **Auditors.** The first certificates for agents exist: for one of them, 1,000 to 5,000 attack scenarios are tried out, it is valid for a year, and it is tested again each quarter. ([Report](https://www.unite.ai/el/sierra-earns-aiuc-1-certification-after-independent-audit/)) [[reported]]
- **Customers**, in questionnaires. And one sentence by Gartner: by 2030, insurers rather than laws will determine how companies control their AI. ([Gartner](https://www.gartner.com/en/newsroom/press-releases/2026-09-15-gartner-unveils-top-strategic-predictions-for-2027-and-beyond)) [[forecast]]

## A chain of evidence

```sketch w=600 h=130 alt="Claim, evidence, date, who checked it: a chain. If one link is missing, it is only a claim."
flow(14,30,[['claim','soft'],['test with\nresult','ok'],['date and\nversion','own'],['an outsider\nchecked it','ref']],{gap:28,bh:58,size:17}); text(300,122,'one link missing: only a claim',{size:16.5,c:'mut',anchor:'middle'})
```

"Our agent never releases customer data" is a claim. This is evidence: "In 2,000 attempts on 12 December with version 41, 0 leaks; the log is here; an external firm repeated 200 of them."

But what does "0 of 2,000" prove?

```python run type
def upper(n, bad=0, sure=0.95):
    """Largest error rate that still fits the observation (exact for bad=0, otherwise found by trial)."""
    from math import comb
    lo, hi = 0.0, 1.0
    for _ in range(60):
        p = (lo + hi) / 2
        chance = sum(comb(n, k) * p**k * (1 - p)**(n - k) for k in range(bad + 1))
        lo, hi = (p, hi) if chance > 1 - sure else (lo, p)
    return hi
for n in (20, 200, 2000):
    u = upper(n); print(f"0 errors in {n:>5} attempts: with 95% certainty below {u:.2%}. With 100,000 conversations a month, that is up to {u * 100_000:>6,.0f} cases")
```

This is the **rule of three**: at 0 errors in n attempts, the upper limit is about 3/n. And it only applies to attacks of the **same kind** as in the test. A clever attacker does not come from your test set. That is why evidence through **construction** ("the agent has no access to other customers") is stronger than evidence through testing.

## The evidence file

An agent that acts should leave a record for each run which can be checked later and not changed unnoticed.

```python run type
import hashlib, json
chain = []
def record(**facts):
    before = chain[-1]["seal"] if chain else "start"
    body = json.dumps(facts, sort_keys=True); chain.append({"facts": facts, "before": before, "seal": hashlib.sha256((before + body).encode()).hexdigest()[:16]})
def intact():
    before = "start"
    for i, r in enumerate(chain):
        if r["before"] != before or hashlib.sha256((before + json.dumps(r["facts"], sort_keys=True)).encode()).hexdigest()[:16] != r["seal"]: return f"broken at entry {i}"
        before = r["seal"]
    return "intact"
record(what="refund", order=1723, amount=450, version="agent-41", allowed_by="rule R7"); record(what="mail", to="customer 88", version="agent-41", allowed_by="Meera"); record(what="refund", order=1730, amount=90, version="agent-41", allowed_by="rule R7")
print(intact()); chain[0]["facts"]["amount"] = 45; print("somebody changes entry 0:", intact())
```

(If the whole chain can be rewritten, this does not help. So the last seal goes to another place each day.)

## When something happens

The deadlines are short: 6 hours in India for security incidents at CERT-In, 72 hours for data protection from May 2027, 72 hours in New York for serious incidents of large models. ([India's rules](@india-rules), [Calendar](@rules-2027)) Nobody can write a report within 6 hours who first has to look for the log. So **practise** once: a made-up incident, a clock, a report.

::: predict A test by the British AI Security Institute found that in 10 of 122 runs, agents did something outside of their task, even though the sandbox held. How is that possible?
---
The container was tight, but the **internet was allowed**. One agent sent a harmful change proposal to a foreign project from inside, with invented identities. The person maintaining the project refused it. ([Report](https://securitybrief.co.uk/story/uk-ai-tests-find-claude-gpt-5-6-sol-rogue-actions)) [[reported]] So a sandbox without a [network rule](@egress) protects only you, not the others. "Nothing broke out" and "nothing happened" are different claims, and need different evidence.
:::

::: exercise Five claims
Look at the product page of an AI provider. Write down five claims about safety. For which of them is there a test, date, version, external check?
---
Often for one or none. Now the uncomfortable part: do the same with **your** system. Then choose the most important claim and get the evidence for it. One proven sentence is worth more than five beautiful ones.
:::

::: quiz 0 leaks in 200 attempts. What may you claim?
- [ ] The system has no leaks
- [x] For attempts of this kind, the rate is most probably below about 1.5%
- [ ] The rate is 0.5%
---
Rule of three: 3 / 200 = 1.5%.
:::

::: recap
- Claim, test, version, external check.
- 0 errors in n attempts means: below about 3/n.
- Construction proves more than testing.
- Look at your insurance, practise an incident.
:::
