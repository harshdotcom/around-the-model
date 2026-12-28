---
title: Answers a program can use
lead: People can read around a strange sentence. Programs cannot. So ask for a form, enforce the form, and then still check the content.
---
## The problem

You ask for the order number. You get "Sure! The order number is 1723." The next program expected `1723`.

The usual form for programs is **JSON**: names and values in curly brackets. A **schema** says which names must be there and what kind of value each one has.

```sketch w=600 h=160 alt="Free text goes through a form with fields order, reason and amount. After that comes a check, then the program."
box(10,50,130,60,'model writes',{c:'heap',fill:'heap',tc:'ink',size:18}); arrow([144,80],[176,80]); box(180,30,130,100,'the form\norder: number\nreason: a, b, c',{c:'ref',tc:'ink',size:15.5}); arrow([314,80],[346,80]); box(350,50,110,60,'is it true?',{c:'ok',fill:'ok',tc:'ink',size:18}); arrow([464,80],[496,80]); box(500,50,90,60,'program',{c:'ref',fill:'ref',tc:'ink',size:18})
```

## How a server can force the form

Remember: before each token, the model gives chances to all tokens. The server can **cross out** those that would break the form, and pick from the rest. This is **constrained decoding**.

```python run type toy
def allowed(so_far):
    """Which characters may come next in  {"order": <digits>}  ?"""
    start = '{"order": '
    if len(so_far) < len(start):
        return {start[len(so_far)]}
    digits = so_far[len(start):]
    return set("0123456789") | ({"}"} if digits else set())

def toy_model(so_far):                       # a stand-in that would like to chat
    wish = "Sure! 1723}"
    done = sum(c.isdigit() for c in so_far)
    return list(wish) if not done else ["1723}"[done]]

text = ""
while not text.endswith("}"):
    options = [c for c in toy_model(text) if c in allowed(text)] or sorted(allowed(text))
    text += options[0]
print(text)
```

The stand-in wanted to begin with "Sure!". It could not, because no letter of it was allowed there.

Hosted models offer this as "structured outputs", and so do the open servers. In vLLM the field is called `structured_outputs`, and older names from many tutorials were removed. ([vLLM documentation](https://docs.vllm.ai/en/stable/cli/serve/)) [[documented]]

## The form is right. Is the content?

::: predict The schema says: `order` is a whole number. The customer never mentioned an order. What will the model write?
---
A number. It **must** write one, the form leaves no other way. So the form itself has created a lie. Always leave a way out: allow the field to be empty, or add a field "found: yes or no".
:::

So the form is only the first of three checks:

```python run type
import json

orders = {1723: "Ravi", 1724: "Meera"}       # from the database, not from the model
REASONS = {"damaged", "late", "wrong item", "unknown"}

def check(text, customer):
    try:
        data = json.loads(text)                                          # 1. is it the form?
    except json.JSONDecodeError:
        return "not a form"
    if not isinstance(data.get("order"), int) or data.get("reason") not in REASONS:
        return "wrong field"                                             # 2. are the values possible?
    if orders.get(data["order"]) != customer:
        return "not this customer's order"                               # 3. are they true?
    return "ok"

print(check('Sure! {"order": 1723}', "Ravi"))
print(check('{"order": 1723, "reason": "bored"}', "Ravi"))
print(check('{"order": 1724, "reason": "late"}', "Ravi"))
print(check('{"order": 1723, "reason": "late"}', "Ravi"))
```

The third check is the one that saves you, and only your own data can do it.

::: exercise Repair instead of refuse
If the first check fails, you can send the model its own text with the error and ask again. Which limits does this loop need?
---
A limit for the tries, usually one or two, and a fixed answer when they are used up ("I could not read this, a person will look at it"). If the third check fails, do not simply ask again: a model that is asked for "a different number" will invent one. Ask the customer.
:::

::: quiz A server guarantees that every answer fits the schema. What is still your job?
- [ ] Nothing
- [x] Checking whether the values are true and allowed
- [ ] Counting the brackets
---
Form is cheap to guarantee. Truth is not.
:::

::: recap
- Programs need a form: names, kinds of values, a list of choices.
- A server can enforce it by crossing out tokens that do not fit.
- Always leave a way to say "not found".
- Check in three steps: the form, the possible values, the truth.
:::
