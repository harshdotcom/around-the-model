---
title: Agents that pay
lead: "\"Buy me the cheapest ticket.\" For this, an agent needs an identity, a limited permission and a way to pay. All three are being built. None is finished."
---
## Why the credit card is not enough

A shop today checks: is this a person, and is it the owner of the card? With an agent, both are wrong, and yet everything can be in order. Three questions need a new answer:

1. **Who are you?** Which agent, by which operator?
2. **What may you do?** Who allowed it, how much, for what, until when?
3. **Who is liable** if something else was bought than was wanted?

```sketch w=600 h=170 alt="A person signs a mandate with limits. The agent shows it to the shop. The shop checks the signature and limits, and the bank pays."
person(50,110,'Asha',{size:18}); arrow([84,76],[134,76]); box(134,42,138,68,'mandate: books,\nup to 800,\nuntil Friday',{c:'own',fill:'own',tc:'ink',size:15}); arrow([274,76],[318,76]); box(322,50,90,52,'agent',{c:'heap',fill:'heap',tc:'ink'}); arrow([416,76],[460,76]); box(464,46,120,60,'shop checks\nthe signature',{c:'ok',fill:'ok',tc:'ink',size:16.5}); text(204,146,'signed on HER device,\nnot by the agent',{size:15.5,c:'own',anchor:'middle'})
```

## A mandate in code

The core of all proposals is the same: the person signs a **limited permission**. The agent carries it but cannot change it.

```python run type
import hashlib, hmac, json
KEY_OF_ASHA = b"stays in the phone"                      # in reality a pair of keys, so that the shop only needs the public part
def sign(m): return hmac.new(KEY_OF_ASHA, json.dumps(m, sort_keys=True).encode(), hashlib.sha256).hexdigest()

mandate = {"id": "m-71", "who": "Asha", "agent": "book-buyer", "max": 800, "currency": "INR", "category": "books", "until": "2027-01-08"}
signature, spent = sign(mandate), {}

def shop(order, m, sig, today, agent):
    if not hmac.compare_digest(sig, sign(m)): return "no: mandate was changed"
    if agent != m["agent"]: return "no: issued for another agent"
    if today > m["until"]: return "no: expired"
    if order["category"] != m["category"]: return "no: not covered"
    if spent.get(m["id"], 0) + order["price"] > m["max"]: return "no: above the limit"
    spent[m["id"]] = spent.get(m["id"], 0) + order["price"]; return f"yes, {m['max'] - spent[m['id']]} remaining"

book = {"category": "books", "price": 450}
print(shop(book, mandate, signature, "2027-01-05", "book-buyer"))
print(shop(book, mandate, signature, "2027-01-05", "book-buyer"))
print(shop(book, {**mandate, "max": 80000}, signature, "2027-01-05", "book-buyer"))
print(shop({"category": "vouchers", "price": 100}, mandate, signature, "2027-01-06", "book-buyer"))
```

Even if a web page [persuades](@injection) the agent to buy vouchers: the mandate does not allow it. The protection lies in the **signature of the person**, not in the intelligence of the agent.

## State at the end of 2026

- **Identity**: a working group of the IETF has a draft on how agents prove who they are. It invents nothing new but uses existing means. Its advice: one fixed name per agent, short-lived credentials, the model never sees a key. ([Draft](https://datatracker.ietf.org/doc/draft-ietf-wimse-aims/)) [[documented]] It is a draft, not a standard.
- **Payments**: Google and Mastercard have handed their proposals over to the **FIDO Alliance**, where two groups are working on it. No dates have been named. ([FIDO](https://fidoalliance.org/?p=89113)) [[documented]]
- **Between machines**: **x402** pays small amounts directly with a web request. Since July 2026 it has had its own foundation with 40 members. ([Linux Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-operational-launch-of-x402-foundation-to-standardize-internet-native-payments-for-AI-agents-and-applications)) [[documented]] The volume so far is tiny: about 53 million dollars, about half of it after removing payments to oneself. ([Overview](https://reap.global/blog/agentic-commerce-protocols)) [[reported]]
- **Setback**: OpenAI withdrew its purchase function in the chat in March 2026 and leaves the purchase to the shops. ([Report](https://www.digitalcommerce360.com/2026/03/06/openai-shifts-checkout-plans-agentic-commerce-strategy/)) [[reported]]

So: many protocols, little money, no winner. [[assessed]]

## What to do now?

**As the operator of a shop**: clean product data, prices in machine-readable form, clear rules for returns. This helps under **every** protocol. And decide whether foreign agents may order from you.

**As a builder of agents**: until further notice, the last step is taken by the person. The agent fills the basket, the person presses "Pay". That is not backward. In 2027 it is the only thing whose liability is clear.

**Prepaid cards with a limit** are an honest interim solution: a card for one purpose, with 800 rupees on it.

::: predict An agent buys the wrong size. Who pays for the return: the customer, the operator of the agent, or the shop?
---
Today, mostly nobody knows, and the contract between you decides. It helps if you can prove what was wanted: the **words of the person** ("size 42"), the mandate, the basket that was shown, the log. So store all four. Whoever has the evidence rarely has the dispute.
:::

::: exercise Limits for a travel agent
Write the mandate for: "Book me a train from Pune to Mumbai on Friday morning." Which fields does it need?
---
Purpose (train, Pune to Mumbai), date, departure between 6 and 10, maximum price including all fees, one ticket, for this named person, valid until Thursday evening, cancellation allowed yes or no. And what the agent must do if nothing fits: **ask**, not take something similar. The fields that you forget are the ones it will fill in by itself.
:::

::: quiz What protects a mandate from being changed by the agent?
- [ ] The agent is instructed not to do so
- [x] It is signed with a key that the agent does not have
- [ ] It is stored in the agent's memory
---
Any change breaks the signature.
:::

::: recap
- Identity, permission, liability: three open questions.
- A mandate: limited, signed by the person, checked by the shop.
- Many protocols, little volume, no finished standard.
- Until then: the agent prepares, the person pays.
:::
