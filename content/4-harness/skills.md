---
title: "Skills: know-how on demand"
lead: A new colleague does not learn the whole handbook by heart. They know that there is one and where to look. The same trick solves the problem of too many instructions.
---
## Three levels

An **agent skill** is a folder with a file `SKILL.md`: at the top a name and a description, below it the instructions, and beside it scripts and templates if necessary. It is an open format since December 2025, and in October 2026 it moved to a foundation. ([Announcement](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)) [[documented]]

```sketch w=600 h=190 alt="Three levels. Level 1: name and one sentence, always loaded, for all skills. Level 2: the instructions, loaded when it fits. Level 3: scripts and templates, opened or run only when used."
box(20,20,170,44,'name + 1 sentence',{c:'own',fill:'own',tc:'ink',size:17}); box(215,20,170,80,'the instructions',{c:'ref',fill:'ref',tc:'ink',size:17}); box(410,20,170,130,'scripts,\ntemplates,\nexamples',{c:'heap',fill:'heap',tc:'ink',size:17}); arrow([192,42],[212,42]); arrow([388,42],[408,42]); text(105,90,'always: 50 tokens',{size:15.5,c:'soft',anchor:'middle'}); text(300,126,'if it fits: 2,000',{size:15.5,c:'soft',anchor:'middle'}); text(495,176,'only if used',{size:15.5,c:'soft',anchor:'middle'})
```

With 40 skills of 2,000 tokens each, "everything in the prompt" means 80,000 tokens. With levels: 2,000, plus the one that is needed.

```python run type
import pathlib, re

def make(name, description, body):
    d = pathlib.Path("skills") / name; d.mkdir(parents=True)
    (d / "SKILL.md").write_text(f"---\nname: {name}\ndescription: {description}\n---\n{body}\n")

make("refund", "Use when a customer wants money back or returns something. Not for exchanges.",
     "1. Find the order.\n2. Run rules.py, never decide the limit yourself.\n3. Propose, do not pay.")
make("invoice-hindi", "Use when an invoice or a reminder must be written in Hindi.",
     "Amounts as ₹ 1,20,000. Address people with आप. Use template.txt.")

def read(path):
    head, body = re.match(r"---\n(.*?)\n---\n(.*)", path.read_text(), re.S).groups()
    return dict(line.split(": ", 1) for line in head.splitlines()), body

skills = {meta["name"]: (meta, body) for meta, body in map(read, sorted(pathlib.Path("skills").glob("*/SKILL.md")))}

catalogue = "\n".join(f"- {n}: {m['description']}" for n, (m, _) in skills.items())
print("always in the context:\n" + catalogue)

def open_skill(name):                       # a tool like any other
    return skills[name][1] if name in skills else f"no skill '{name}'. There are: {', '.join(skills)}"

print("\nafter open_skill('refund'):\n" + open_skill("refund"))
```

## The description is everything

The model decides by this **one sentence** whether to open the skill. "Helps with refunds" is too vague. Good: **when** to use it, with words that people really use, and **when not**.

::: predict Your skill for invoices is almost never opened, although there are many invoices. What do you check?
---
The words. People write "bill", "receipt", "reminder", "payment slip". If the description only says "invoice", the model sees no connection. Collect 20 real sentences, and test: is the right skill opened? And equally: 20 sentences for which it must **not** be opened.
:::

## The project file

For programming agents, there is a second common form: **one** file `AGENTS.md` in the project, which is always read. OpenAI's experience: about 100 lines, as a **map** and not as a handbook. It says where everything is. ([Harness engineering](https://www.openai.com/index/harness-engineering)) [[reported]] A good beginning:

```text
# Kaveri Books
- Start: `make dev`   Test: `make check` (2 min)   Only one: `make test T=name`
- Code in src/, one folder per area. Rules for money: docs/money.md
- Never edit: src/generated/ (comes from `make gen`)
- Done means: `make check` is green and the change has a test
```

Everything that can be found out by looking does not belong in it.

## And tool cards?

The same idea: with many tools, the model gets only a **search for tools** at first. Anthropic reports for one test: instead of 77,000 tokens only 8,700, and the right tool was chosen in 74% instead of 49% of the cases with the model of that time. ([Advanced tool use](https://www.anthropic.com/research/advanced-tool-use), November 2025) [[reported]]

::: trap A skill is a program
A foreign skill contains instructions that your agent will follow, and scripts that it will run. Treat it like a foreign program: read it, fix the version, and test it in a [sandbox](@what-sandbox).
:::

::: exercise Write a skill
For something you explain to new colleagues again and again. Description in two sentences, body at most 15 lines.
---
Check it with three questions. Does the description say when **not**? Does the body contain only what a clever newcomer does **not** know? Is everything that must be exact in a script instead of in words? The best test: give it to a new colleague. If they manage it, the agent often will too.
:::

::: quiz What is always in the context?
- [x] Name and description of every skill
- [ ] The complete instructions of all skills
- [ ] The scripts
---
This is what makes 100 skills possible without filling the desk.
:::

::: recap
- Three levels: sentence, instructions, scripts.
- The sentence says when and when not.
- The project file is a map of about 100 lines.
- Foreign skills are foreign code.
:::
