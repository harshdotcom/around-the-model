---
title: Set up your workshop
lead: Python, an editor, and a stand-in model that runs on your own computer for free. Ten minutes.
---
## What you need

- **Python 3.11 or newer** from [python.org](https://www.python.org/downloads/). Almost every example uses only what comes with it. On a Mac, do not use the older Python that comes with Apple's tools.
- **An editor**, such as [VS Code](https://code.visualstudio.com).
- **A terminal.** In VS Code: menu Terminal, New Terminal.

You do not need to know Python well. New words are explained when they appear, and most programs are under 30 lines. The results on these pages come from Python {{python}} on Linux.

```sh plain
$ mkdir around-the-model
$ cd around-the-model
$ python3 --version
```

## The bits of Python you will see

```python run type
prices = {"small": 0.10, "large": 4.00}     # a dictionary: look up a value by its name

def cost(model, tokens):                    # a function: a named piece of work
    return prices[model] * tokens / 1_000_000

for model in prices:                        # do this once for each name
    print(f"{model:<6} {cost(model, 250_000):.3f} dollars")
```

- `f"..."` is text with holes. `{model:<6}` fills in the value, six letters wide. `{...:.3f}` shows three decimals.
- `1_000_000` is one million. The lines are only there for your eyes.
- `# ...` is a note for people. Python ignores it.

## A model server that costs nothing

Real model servers are programs that listen on the network. You send them a list of **messages** and get a message back. Many different servers understand the same format, so we make a stand-in that understands it too.

Save this as `standin.py`. You can copy it, no need to type this one.

```python src=standin/standin.py plain
```

It is honest about what it is: it returns the sentence that shares the most words with your question. No understanding at all. But from the outside it behaves like a server: it reads tokens, writes tokens, takes time, and reports what it used.

Now the program that asks. Save it as `ask.py`, beside the first one.

```python src=standin/ask.py plain
```

Start the server in one terminal and ask from a second one:

```sh run use=standin
$ python3 standin.py 8000 > server.log & sleep 1
$ python3 ask.py
$ kill %1
```

`prompt_tokens` is what the model read, `completion_tokens` is what it wrote. You will meet these two numbers in nearly every lesson.

::: exercise Break it, then read the answer
Ask the stand-in "Can I bring my dog?" by changing the last lines of `ask.py`. What does it say, and why is that a good answer?
---
It says "I do not know.", because no sentence shares a word with the question. For a real product this is exactly what you want when the facts are missing. A real model often gives a confident guess instead. Later you will build the part that notices.
:::

## Later: a real model

The program `ask.py` reads the address, the model's name and the key from its surroundings. So the same file can talk to a real server, without a changed line:

```sh plain
$ export MODEL_URL=http://127.0.0.1:11434/v1     # for example Ollama on your own Mac
$ export MODEL_NAME=the-name-of-your-model
$ python3 ask.py
```

[Run a model on your own computer](@run-local) shows how to get there, free and without a network connection. Nothing before that lesson needs it.

::: trap Keys do not belong in files
If you use a paid service, put its key into the terminal's surroundings as above, never into a file you might publish. How agents get by without ever seeing the key is [a lesson of its own](@secret-proxy).
:::

::: recap
- Python and an editor are enough. The model is a stand-in, and it is free.
- A model server takes messages and gives back a message and a count of tokens.
- The same small client can later talk to a real model.
:::
