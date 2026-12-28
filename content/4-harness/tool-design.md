---
title: Designing tools for a reader
lead: A tool for programmers and a tool for a model are not the same. The programmer reads the documentation once. The model has just met your tool and has two seconds.
---
## From one tool to a good tool

You know the four [parts of a tool](@tools). Here is how to make them better. The same function in three versions:

```python run type
import datetime

BOOKINGS = [{"id": f"b{i:04}", "room": ["Ganga", "Yamuna", "Kaveri"][i % 3], "day": f"2027-01-{i % 28 + 1:02}", "by": f"u{i % 9}",
             "created_ts": 1767200000 + i, "etag": f"w/{i:08x}"} for i in range(60)]

def v1(filter=None):                                       # "gives the bookings"
    return [b for b in BOOKINGS if not filter or filter in str(b)]

def v2(room, day):                                         # narrow question, but everything back
    return [b for b in BOOKINGS if b["room"] == room and b["day"] == day]

def v3(room: str, day: str):
    """Is a room free on a day? room: Ganga, Yamuna or Kaveri. day: like 2027-01-12."""
    rooms = {"ganga": "Ganga", "yamuna": "Yamuna", "kaveri": "Kaveri"}
    if room.lower() not in rooms: return f"no room '{room}'. Rooms: {', '.join(rooms.values())}"
    try: datetime.date.fromisoformat(day)
    except ValueError: return f"day '{day}' is not readable. Write it like 2027-01-12"
    taken = [b for b in BOOKINGS if b["room"] == rooms[room.lower()] and b["day"] == day]
    if not taken: return f"{rooms[room.lower()]} is free on {day}."
    free = [r for r in rooms.values() if not any(b["room"] == r and b["day"] == day for b in BOOKINGS)]
    return f"{rooms[room.lower()]} is taken on {day}. Free that day: {', '.join(free) or 'none'}."

print("v1:", len(str(v1())), "characters")
print("v2:", str(v2("Ganga", "2027-01-10"))[:150], "...")
print("v3:", v3("ganga", "2027-01-10"))
print("v3:", v3("Ganga", "12 January"))
print("v3:", v3("Narmada", "2027-01-10"))
```

What became better from v1 to v3?

1. **It answers a question** and does not hand out a table.
2. **It forgives** small and capital letters.
3. **Every error says what would be right.**
4. **It thinks ahead**: "taken, but these are free" saves the next call.
5. **No machine numbers**: `etag` and `created_ts` help nobody.

## Seven rules

- **By task, not by interface.** "Book a room" instead of `POST /v2/bookings`.
- **One clear name**, verb first: `find_room`, `book_room`.
- **Few inputs**, with a fixed choice where possible.
- **Names instead of numbers.** Models confuse `b0147` and `b0174`. If a number is necessary, return it together with a name.
- **Make mistakes impossible.** If paths are always confused, demand absolute paths.
- **Say what has changed.** "Booked. Ganga, 4 January, 10:00" and not "OK".
- **Short as standard, long on demand**: `detail="full"`.

::: predict In a test, "delete_file(path)" deletes the wrong file in 1 of 200 cases. How do you repair this without a word to the model?
---
Replace deleting by **moving into a bin**, with a second tool `restore`. The error remains in 1 of 200 cases, but it costs nothing any more. Next, let the tool accept only files that the agent has **opened in this run**. The best tools have a design in which the mistake does no harm.
:::

## Let the agent test

The best way to better tools:

1. Write 20 tasks that need the tools.
2. Let the agent do them. **Read** what it did.
3. Look for: wrong tool, wrong input, repeated calls, ignored results.
4. Change **one** description or message. Measure again.

LangChain found with one model: the same hint was ignored in the **description** of a tool, but followed when it stood in its **output**. ([Tuning the harness](https://langchain.com/blog/tuning-the-harness-not-the-model-a-nemotron-3-ultra-playbook), July 2026) [[reported]] So where something stands counts as much as what it says.

::: exercise Better, please
`update_customer(data: object)`: "Updates customer data." What goes wrong, and what do you build instead?
---
Which fields exist? What happens with fields that are missing, are they emptied? The agent guesses. Better are several narrow tools: `change_delivery_address(customer, street, city, postcode)`, `add_phone`. Each shows the old and the new value in the answer: "Address changed from A to B." And anything that touches money or login does not exist as a tool.
:::

::: quiz What is the best answer of a tool that found nothing?
- [ ] An empty list
- [ ] "Error 404"
- [x] "No order 9. Numbers have four digits. Search by name with find_by_name."
---
The answer is the only thing the model knows about what has just happened.
:::

::: recap
- A tool answers a question of the task.
- Forgiving inputs, errors with a way out, results without machine rubbish.
- Make mistakes harmless instead of forbidding them.
- Let the agent use it, read, improve one thing, measure.
:::
