---
title: Tools, the agent's hands
lead: A tool is an ordinary function with a description for a reader who has never seen your company. Most of an agent's mistakes are mistakes in this description.
---
## Four parts

```sketch w=600 h=190 alt="A tool card with name, description, input form and result. The first three are read by the model before, the last after the call."
box(20,20,250,150,'',{c:'ref',sw:2.6}); [['name','find_order',44],['when to use it','"by number, not by name"',76],['input form','number: whole number',108],['result','short text, also for errors',140]].forEach(([a,b,y])=>{text(34,y,a,{size:15,c:'soft'}); text(34,y+17,b,{size:16.5})}); arrow([276,70],[336,70]); text(344,64,'the model reads this',{size:18,c:'heap'}); text(344,86,'before it chooses',{size:18,c:'heap'}); arrow([276,146],[336,146]); text(344,152,'and this after the call',{size:18,c:'own'})
```

The name, the description and the form go into the prompt, in **every** call. The function itself never does. The model does not know your code. It knows only the card.

## From function to card

```python run type
import inspect, json

def find_order(number: int) -> str:
    """Where is an order right now? Needs the order number (4 digits).
    If the customer has no number, use find_orders_by_email instead."""
    return {1723: "left the warehouse on Monday"}.get(number, f"no order {number}. Ask the customer to check the number.")

KINDS = {int: "integer", str: "string", float: "number", bool: "boolean"}

def card(f):
    inputs = inspect.signature(f).parameters
    return {"name": f.__name__, "description": inspect.cleandoc(f.__doc__),
            "input_schema": {"type": "object", "required": list(inputs),
                             "properties": {n: {"type": KINDS[p.annotation]} for n, p in inputs.items()}}}

print(json.dumps(card(find_order), indent=1))

def call(f, given):
    """Check the form before anything runs. The model's input is input from outside."""
    for name, p in inspect.signature(f).parameters.items():
        if not isinstance(given.get(name), p.annotation):
            return f"error: '{name}' must be {KINDS[p.annotation]}, got {given.get(name)!r}"
    return f(**given)

print(call(find_order, {"number": 1723}))
print(call(find_order, {"number": "seventeen"}))
print(call(find_order, {"number": 9}))
```

::: predict There are two tools: `get_data` ("gets data") and `fetch_info` ("fetches information"). The user asks for an order. Which will the model choose?
---
A coin toss. For you, the difference is obvious because you wrote them. Description means: **when** do I use this and when the other one? If you need more than ten seconds to explain the difference, make one tool out of two.
:::

## Reading and changing are two worlds

| | Reading | Changing |
|---|---|---|
| Examples | look up, search, calculate | send, pay, delete, write |
| If it runs twice | No problem | Perhaps two payments |
| Several at once | Fine | Dangerous |
| Without asking? | Mostly yes | Depends on [permission](@permissions) |

Write into every card which of the two it is. And never build a tool that does **both**, such as "find and cancel".

## How many?

Every card costs tokens in every call and makes the choice harder. OpenAI's guide reports that some systems handle more than 15 clearly different tools well, while others already struggle with fewer than 10 that overlap. ([Practical guide](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/)) [[reported]] So it depends less on the number than on the **difference**. For very many tools there are ways to load cards only when needed: [Skills](@skills).

::: trap The Swiss army knife
A tool `run_sql(query)` can do everything. That is the problem. The model must know your whole database, and one wrong word deletes a table. `find_order(number)` can do little, but this safely. Start narrow. If you find that a wide tool is really needed, give it a [sandbox](@what-sandbox) and an account that may only read.
:::

::: exercise Write a card
For a tool that books a meeting room. Name, description with "when not", inputs, the result in case of success and two errors.
---
`book_room`: "Books a room for the signed-in person. Use find_free_rooms first. Not for changing an existing booking (use move_booking)." Inputs: `room` (one of the list), `start`, `minutes` (15 to 240), `title`. Success: "Booked: Room Ganga, Tue 5 Jan, 10:00-10:30. Number B-881." Errors: "Ganga is taken 10:00-11:00. Free then: Yamuna, Kaveri." and "start is in the past. Today is 28 December 2026."
:::

::: quiz The agent keeps passing a customer's name to a tool that needs a number. What do you change first?
- [ ] The model
- [x] The description and the error text of the tool
- [ ] The temperature
---
"Needs the number. If you only have a name, use ..." The repair usually takes two minutes.
:::

::: recap
- Name, when to use it, input form, result. The model sees only this card.
- Check the input before the function runs.
- Separate reading from changing.
- Few tools that are clearly different, and narrow ones first.
:::
