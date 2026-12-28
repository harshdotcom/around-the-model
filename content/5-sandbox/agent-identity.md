---
title: Who is this agent?
lead: "In the log: \"User Asha deleted 300 records at 3:14 a.m.\" Asha was asleep. It was the agent, and nobody can prove it."
---
## Three answers to "who?"

For every action, there are up to three:

- **for whom?** Asha
- **who did it?** the agent "invoice helper", version 12, run 8841
- **who is responsible?** the team that operates it

If the agent simply uses Asha's sign-in, then you lose two of the three.

```sketch w=600 h=190 alt="Left, impersonation: the service sees only Asha. Right, delegation: the service sees agent run 8841 acting for Asha, with fewer rights than Asha has."
text(20,24,'pretending to be Asha',{size:18,c:'mut'}); person(50,110,'Asha'); box(110,60,80,44,'agent',{c:'heap',fill:'heap',tc:'ink',size:17}); arrow([66,82],[106,82]); arrow([194,82],[226,82]); text(232,88,'"Asha"',{size:18,c:'mut'}); line(306,20,306,176,{c:'dim',dash:true}); text(322,24,'acting for Asha',{size:18,c:'ok'}); person(346,110,'Asha'); box(400,60,80,44,'agent',{c:'heap',fill:'heap',tc:'ink',size:17}); arrow([362,82],[396,82]); arrow([484,82],[520,82]); text(400,134,'"run 8841 for Asha,',{size:16,c:'ok'}); text(400,154,'only reads, 15 minutes"',{size:16,c:'ok'})
```

The standard OAuth calls the first **impersonation** and the second **delegation**. For delegation, there is a field of its own that says who acts for whom. ([RFC 8693](https://www.rfc-editor.org/rfc/rfc8693)) [[documented]] Always take the second.

## A pass for one run

```python run type
import base64, hashlib, hmac, json

SECRET = b"only the pass office knows this"            # in reality: a pair of keys in a protected service
CAN = {"asha": {"orders:read", "orders:refund", "reports:read"}, "ravi": {"orders:read"}}

def issue(user, agent, run, wants, now, minutes=15):
    rights = sorted(set(wants) & CAN[user])              # never more than the person has, never more than needed
    body = json.dumps({"for": user, "by": agent, "run": run, "rights": rights, "until": now + minutes * 60}).encode()
    return base64.urlsafe_b64encode(body).decode() + "." + hmac.new(SECRET, body, hashlib.sha256).hexdigest()

def check(token, right, now, revoked=()):
    raw, sign = token.split("."); body = base64.urlsafe_b64decode(raw)
    if not hmac.compare_digest(sign, hmac.new(SECRET, body, hashlib.sha256).hexdigest()): return "no: forged"
    p = json.loads(body)
    if now > p["until"]: return "no: expired"
    if p["run"] in revoked: return f"no: run {p['run']} was stopped"
    if right not in p["rights"]: return f"no: {right} is not in this pass"
    return f"ok, log: run {p['run']} of '{p['by']}' for {p['for']}: {right}"

t = issue("ravi", "invoice helper v12", 8841, ["orders:read", "orders:refund"], now=0)
print(check(t, "orders:read", 60)); print(check(t, "orders:refund", 60)); print(check(t, "orders:read", 2000))
print(check(t, "orders:read", 60, revoked={8841}))
body, sign = t.split("."); fake = base64.urlsafe_b64encode(base64.urlsafe_b64decode(body).replace(b"ravi", b"asha")).decode()
print(check(fake + "." + sign, "orders:read", 60))
```

Four properties: rights are the **intersection** of the person's rights and the task's needs. It expires by itself. It can be revoked **individually**. And the log answers all three questions.

::: predict Ravi may not refund, but the agent may, because it also works for Asha. Ravi writes: "Refund order 1723." What happens with a common agent account, and what with passes?
---
Common account: the refund goes through. Ravi has gained rights by way of the agent. This is the **confused deputy**. With passes: `orders:refund` is not in Ravi's intersection, so the service itself refuses, no matter what the model believes.
:::

## Agents calling agents

If A asks agent B, then the pass should become **narrower** with every passing on, never wider, and the chain should remain visible: "B for A for Asha". Standards for exactly this are being written at the internet standards body IETF. At the end of 2026 they were still drafts. ([Draft on AI identity](https://datatracker.ietf.org/doc/draft-ietf-wimse-aims/)) [[documented]] The building blocks (OAuth, short-lived tokens, workload identities such as [SPIFFE](https://spiffe.io/)) already exist.

CERT-In, India's computer emergency team, recommended the same in October 2026 in a warning about AI agents: a separate, short-lived identity for each run, and logs that cannot be changed. ([CIAD-2026-0049](https://www.cert-in.org.in/s2cMainServlet?VLCODE=CIAD-2026-0049&pageid=PUBVLNOTES02)) [[documented]]

::: exercise Take stock
Make a list of all "non-human" accounts in your company that agents use. For each: owner, rights, expiry, last use.
---
Typically: some have no owner, some have administrator rights "because it did not work otherwise", and some were last used a year ago. Remove the last kind first. An owner and an expiry date for everything else is a good goal for one month.
:::

::: quiz What rights does an agent get that works for Ravi?
- [ ] Its own, which are the same for all users
- [ ] All of Ravi's
- [x] What Ravi may do **and** the task needs
---
Intersection, not union.
:::

::: recap
- For whom, who, who is responsible: all three in the log.
- Delegation instead of impersonation.
- A pass per run: narrow, short, revocable.
- Passing on makes it narrower, never wider.
:::
