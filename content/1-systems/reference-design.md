---
title: The parts of an AI product
lead: Before we improve single parts, one drawing with all of them. Most AI products on earth are a variation of it.
---
## Follow one question

A customer of Kaveri Books, a small online bookshop we use in many examples, types: "Where is my order?" Follow the arrows.

```sketch w=600 h=360 alt="The app sends the question to the gateway, which checks who is asking and the limits. The orchestrator collects context from the search and the order database, calls the model through the model gateway, checks the answer and sends it back. Everything writes to the trace store."
box(10,20,90,54,'app',{c:'soft',tc:'ink'}); arrow([104,47],[146,47]); box(150,20,110,54,'front door',{c:'ok',fill:'ok',tc:'ink',size:18}); arrow([264,47],[306,47]); box(310,20,150,54,'orchestrator',{c:'ref',fill:'ref',tc:'ink'});
box(150,130,110,54,'orders',{c:'own',fill:'own',tc:'ink'}); box(280,130,110,54,'documents',{c:'own',fill:'own',tc:'ink',size:18}); box(410,130,170,54,'model gateway',{c:'ref',tc:'ink',size:18}); arrow([350,78],[215,126],{both:true}); arrow([375,78],[340,126],{both:true}); arrow([410,78],[480,126],{both:true});
box(330,236,110,54,'small model',{c:'heap',fill:'heap',tc:'ink',size:17}); box(460,236,120,54,'large model',{c:'heap',fill:'heap',tc:'ink',size:17}); arrow([470,188],[395,232]); arrow([505,188],[520,232]);
box(10,236,220,54,'traces, tests, costs',{c:'ok',tc:'ink',size:18}); arrow([100,200],[100,232],{c:'soft'}); text(20,192,'everyone reports',{size:16,c:'soft'}); text(10,340,'blue: your code   yellow: your data   purple: rented or your own',{size:17,c:'soft'})
```

1. The **front door** (gateway) checks who is asking and how often. Nobody else gets in.
2. The **orchestrator** is your program. It decides what happens in which order.
3. It fetches **facts**: the order from the database, the delivery rules from the documents.
4. It builds the prompt and asks the **model gateway**, a small program that knows all models, their keys and their prices, and that can switch to a second one.
5. It **checks** the answer and sends it back.
6. Every step writes a line into the **trace**: what went in, what came out, how long, how much.

## In code, the whole thing is short

```python run type toy
orders = {"ravi": "Order 1723 left the warehouse on Monday."}
documents = ["Delivery takes 3 to 5 days.", "Returns are free for 30 days."]
trace = []

def front_door(user):
    return user in orders

def collect(user, question):
    words = set(question.lower().split())
    found = [d for d in documents if words & set(d.lower().split())]
    return [orders[user]] + found

def model(prompt):                      # a stand-in: repeats the first fact
    return prompt.split("\n")[1]

def answer(user, question):
    if not front_door(user):
        return "Please sign in."
    facts = collect(user, question)
    prompt = "Answer only from these facts:\n" + "\n".join(facts) + "\nQuestion: " + question
    text = model(prompt)
    trace.append({"user": user, "facts": len(facts), "in": len(prompt.split()), "out": len(text.split())})
    return text if text in facts else "A colleague will answer you."

print(answer("ravi", "where is my order"))
print(answer("eve", "where is my order"))
print(trace)
```

Notice what is **not** inside the model: who the user is, which order belongs to them, whether the answer may go out. A model must never decide who may see what.

::: idea Where should a rule live?
If breaking the rule would cost money, break the law or hurt somebody, it belongs in ordinary code. If it is about tone and style, it may live in the prompt.
:::

## Why a gateway for the models?

It looks like one box too many. It earns its place on the first bad day:

- The keys lie in **one** place and not in twelve services.
- If a vendor is down, it switches to a second one. ([Failures](@failures))
- It counts tokens for each customer and stops at a limit. ([Tenants](@tenants))
- When a model is retired, you change one line.

::: predict The order database is slow today. Which box do the users blame?
---
"The AI is slow." They see only one thing. So measure every step separately, or you will optimise the model while the database is the problem. ([Observability](@observability))
:::

::: exercise Draw your own
Choose an AI feature you know, for example the summary of a meeting. Which boxes does it need, and which can you leave out in the first version?
---
A meeting summary: app, front door, orchestrator, one model, traces. No document search, no second model, no memory. Start with the fewest boxes that can work, but keep the traces from the first day. Without them you cannot know what to add next.
:::

::: quiz A user asks for another customer's order. Which part must refuse?
- [ ] The model, because its instructions forbid it
- [x] The code that fetches the data, because it only looks up orders of the signed-in user
- [ ] The app, by hiding the button
---
If the data never reaches the prompt, no clever question can bring it out.
:::

::: recap
- Front door, orchestrator, data, model gateway, checks, traces.
- The orchestrator is ordinary code and the heart of the system.
- Rules that matter live in code.
- Begin small, but record everything from day one.
:::
