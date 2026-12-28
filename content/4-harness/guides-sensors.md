---
title: Guides and sensors
lead: You can influence an agent in two ways. Tell it something before it acts, or let it feel something after it has acted. Most teams do too much of the first and too little of the second.
---
## Before and after

- **Guide**: works **before** the act. Rules, examples, a file with instructions, a good tool description.
- **Sensor**: works **after** the act. Tests, a type checker, a comparison with the database, a second reader.

Birgitta Böckeler of Thoughtworks put this order into words in April 2026. Böckeler adds a second question: is it **computed** (code, always the same, cheap) or **judged** (a model, flexible, not always right)? ([Harness engineering](https://www.martinfowler.com/articles/harness-engineering.html)) [[documented]]

```sketch w=600 h=230 alt="A table with two columns, before the act and after the act, and two rows, computed by code and judged by a model, with examples in each field."
text(230,26,'before: guide',{size:19,c:'own',anchor:'middle'}); text(470,26,'after: sensor',{size:19,c:'ok',anchor:'middle'}); text(10,84,'code',{size:19,c:'ref'}); text(10,176,'model',{size:19,c:'heap'}); box(120,42,220,74,'template, allowed list,\nready-made script',{c:'own',tc:'ink',size:17}); box(360,42,220,74,'tests, types, limits,\ncompare with database',{c:'ok',fill:'ok',tc:'ink',size:17}); box(120,132,220,74,'instructions, examples,\nskills',{c:'own',tc:'ink',size:17}); box(360,132,220,74,'second reader\nwith a list of criteria',{c:'ok',tc:'ink',size:17})
```

**Fill the field at the top right first.** It costs almost nothing, never gets tired and cannot be talked round.

## A sensor that helps instead of scolding

The most valuable part of a sensor is its **message**. It goes straight into the model's context. So write it for a reader who wants to repair the thing now.

```python run type
import ast

def poor(source):
    return "check failed" if "print(" in source else "ok"

RULES = {"print": "Use log.info(...) from shop.log instead of print. Example: log.info('order %s', number)",
         "eval": "Never use eval. For reading data use json.loads(text)."}

def helpful(source):
    messages = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Call) and getattr(node.func, "id", None) in RULES:
            messages.append(f"line {node.lineno}: {node.func.id} is not allowed here. {RULES[node.func.id]}")
        if isinstance(node, ast.FunctionDef) and node.end_lineno - node.lineno > 40:
            messages.append(f"line {node.lineno}: {node.name} is too long. Split it into functions of up to 40 lines.")
    return "\n".join(messages) or "ok"

code = "def total(prices):\n    print('adding')\n    return eval('+'.join(prices))\n"
print("poor   :", poor(code))
print("helpful:", helpful(code))
```

OpenAI reports the same trick from a project in which agents wrote about a million lines: their own checking programs whose error messages say **how to repair it**. ([Harness engineering](https://www.openai.com/index/harness-engineering), February 2026) [[reported]]

::: predict A rule stands in the prompt, and the agent breaks it in 1 of 20 cases. You write it in capitals. What happens?
---
Perhaps 1 of 30. And the other rules lose a little attention. A sensor in code finds it in 20 of 20 cases and leaves the prompt short. The order: **first** build the sensor. Then the rule in the prompt often becomes unnecessary, because the agent learns it from the message.
:::

## The way of a mistake

Each mistake that you see goes through this staircase, from the bottom. Take the first step that is possible.

1. Can it be made **impossible**? (The tool does not have this function.)
2. Can code **notice** it? (Test, limit.)
3. Can a better **message or description** avoid it?
4. Can a **second reader** find it?
5. Only then: a **sentence in the prompt**.

Most people start at 5.

::: exercise Take the stairs
The mistake: "The agent answers customers in English, although they wrote in Hindi." Find an answer for each step.
---
1. Code recognises the language of the question and sets the field `language` itself. 2. Code compares the language of the answer with it, before sending; if different, once again. 3. The template for the answer contains "Answer in: Hindi" as the last line, directly before the answer. 4. A judge samples 2%. 5. "Always answer in the customer's language." Steps 1 and 2 together solve it.
:::

::: quiz What is a sensor?
- [ ] An instruction at the beginning of the prompt
- [x] A check after the act, whose result the agent gets to see
- [ ] A program that counts tokens
---
The second half matters: a check whose result goes only to people does not help the agent to repair.
:::

::: recap
- Guides before, sensors after. Computed or judged.
- Begin with sensors in code.
- The message says how to repair it.
- A sentence in the prompt is the last step, not the first.
:::
