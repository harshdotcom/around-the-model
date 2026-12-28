---
title: Letting it write code
lead: Instead of calling twenty tools one after the other, the agent writes a small program that does it. That saves an astonishing number of tokens, and it makes a sandbox compulsory.
---
## The detour through the head

"Which of our 200 customers in Pune have not ordered for 90 days?" With ordinary tools: fetch the list (200 names go through the context), then 200 calls for the last order (200 results go through the context), then calculate **in the head**. Slow, expensive, and models are bad at counting.

With code, the model writes ten lines. The data flows **through the program**, and only the answer reaches the context.

```sketch w=600 h=210 alt="Above, every result goes through the model. Below, the model writes a program once, the program calls the tools, and only the final result returns."
text(10,24,'call by call',{size:18,c:'mut'}); box(20,40,100,44,'model',{c:'heap',fill:'heap',tc:'ink'}); box(330,40,120,44,'200 calls',{c:'ref',fill:'ref',tc:'ink',size:18}); arrow([124,52],[326,52],{both:true,c:'mut'}); arrow([124,72],[326,72],{both:true,c:'mut'}); text(464,68,'all data through\nthe context',{size:15.5,c:'mut'}); text(10,124,'with code',{size:18,c:'ok'}); box(20,140,100,44,'model',{c:'heap',fill:'heap',tc:'ink'}); box(200,134,140,56,'program in\na sandbox',{c:'ok',fill:'ok',tc:'ink',size:17}); box(440,140,120,44,'200 calls',{c:'ref',fill:'ref',tc:'ink',size:18}); arrow([124,152],[196,152]); arrow([196,174],[124,174],{c:'ok'}); arrow([344,162],[436,162],{both:true}); text(160,206,'1 line back',{size:15.5,c:'ok',anchor:'middle'})
```

```python run type toy
import contextlib, io, json

customers = [{"id": i, "city": ["Pune", "Mumbai"][i % 2], "name": f"customer {i}"} for i in range(400)]
def list_customers(): return customers
def last_order_days(id): return (id * 37) % 200

# way 1: every result goes through the context
through_context = len(json.dumps(list_customers()))
through_context += sum(len(f"last_order_days({c['id']}) -> {last_order_days(c['id'])}") for c in customers if c["city"] == "Pune")

# way 2: the model writes this program (here it is written down in advance)
program = """
quiet = [c["name"] for c in list_customers() if c["city"] == "Pune" and last_order_days(c["id"]) > 90]
print(len(quiet), "customers, for example", quiet[:3])
"""
out = io.StringIO()
with contextlib.redirect_stdout(out):
    exec(program, {"list_customers": list_customers, "last_order_days": last_order_days})
print(out.getvalue().strip())
print(f"characters through the context: {through_context:,} against {len(program) + len(out.getvalue())}")
```

Anthropic reports an example in which it was 2,000 instead of 150,000 tokens. ([Code execution with MCP](https://www.anthropic.com/research/code-execution-with-mcp), November 2025) [[reported]]

::: trap `exec` is not a sandbox
The example uses `exec` in the same program. That is all right only because **we** wrote the program. As soon as a model writes it, it can do everything your program can: read keys, delete files, send data. Not even an "empty" list of functions helps in Python; there are always ways out. Code from a model runs in a [real sandbox](@what-sandbox), without exception.
:::

## What the program may call

Inside the sandbox, do not give the program access to the database, but to your **tools**. The calls go out to the harness, which checks permissions as always. So the program can combine freely, but only what is allowed.

::: predict The program calls `refund()` in a loop for 180 customers. What does your permission check say, which asks a person for each refund?
---
180 questions, or worse: one yes for "run the program", and nobody has seen the 180 refunds. So: changing tools are **not** callable from code, or there is a limit ("at most 3 per program"), or the program only produces a **list** that a person then approves as a whole.
:::

## When not?

- One or two calls: code is a detour.
- If the model has to **read and judge** the results: "Which of these mails sounds angry?" There it needs the text itself.
- Without a sandbox: never.

::: exercise Which way?
(a) Average price of 3,000 orders. (b) Summary of one contract. (c) Compare two folders with 500 files. (d) Look up one phone number.
---
(a) code: calculating is no job for a language model. (b) read directly. (c) code for the comparison, then read only the differing files. (d) one ordinary call.
:::

::: quiz What is the main gain?
- [ ] Programs are more creative
- [x] Intermediate results do not pass through the context, and calculating is exact
- [ ] No tools are needed any more
---
And the price is: you need a proper sandbox. That is what part 5 is for.
:::

::: recap
- The model writes a program, the data stays outside the context.
- Exact, fast and cheap for many or large steps.
- Changing tools only with a limit or as a list.
- Code from a model always runs in a sandbox.
:::
