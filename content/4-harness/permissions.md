---
title: Permissions in code
lead: "\"Please never delete anything\" is a request. A function that refuses to delete is a rule. This lesson turns requests into rules."
---
## Three answers

For every call, before it runs, a small function answers: **yes**, **no**, or **ask a person**. It sees the tool, the input, who started the run, and what has already happened. The model has no influence on it.

```sketch w=600 h=200 alt="Every call goes through a gate made of ordinary code. Yes leads to the tool, ask leads to a person, no leads back to the model with a reason."
box(20,70,110,50,'model\nwants to',{c:'heap',fill:'heap',tc:'ink',size:17}); arrow([134,95],[196,95]); box(200,60,120,70,'gate\n(code)',{c:'ok',fill:'ok',tc:'ink'}); arrow([324,80],[416,40],{c:'ok',label:'yes'}); arrow([324,95],[416,95],{c:'own',label:'ask'}); arrow([324,112],[416,156],{c:'mut'}); text(352,150,'no',{size:18,c:'mut'}); box(420,18,150,42,'tool runs',{c:'ref',tc:'ink',size:18}); box(420,74,150,42,'person',{c:'own',tc:'ink',size:18}); box(420,134,150,52,'back, with\nthe reason',{c:'mut',tc:'ink',size:16.5})
```

```python run type
import fnmatch

RULES = [   # the first that fits wins; at the end: no
    ("no",  "read_file",  lambda a, s: fnmatch.fnmatch(a["path"], "*secret*") or ".." in a["path"], "secrets are never read"),
    ("yes", "read_file",  lambda a, s: a["path"].startswith("project/"), ""),
    ("yes", "search",     lambda a, s: True, ""),
    ("no",  "refund",     lambda a, s: a["amount"] > 10_000, "above 10,000 only in the office"),
    ("ask", "refund",     lambda a, s: a["amount"] > 500 or s["refunds_today"] >= 5, "large, or many today"),
    ("yes", "refund",     lambda a, s: True, ""),
    ("ask", "send_mail",  lambda a, s: s["read_foreign_text"], "after reading foreign text, a person must look"),
    ("yes", "send_mail",  lambda a, s: a["to"].endswith("@kaveri.example"), ""),
]

def gate(tool, args, state):
    for answer, name, fits, why in RULES:
        if name == tool and fits(args, state):
            return answer, why
    return "no", f"no rule allows {tool}"

state = {"refunds_today": 0, "read_foreign_text": False}
tests = [("read_file", {"path": "project/readme.md"}), ("read_file", {"path": "project/../secret.txt"}), ("refund", {"amount": 300}),
         ("refund", {"amount": 900}), ("refund", {"amount": 50_000}), ("delete_table", {"name": "orders"}), ("send_mail", {"to": "asha@kaveri.example"})]
for t, a in tests: print(f"{gate(t, a, state)[0]:<4}{t} {a}  {gate(t, a, state)[1]}")
state["read_foreign_text"] = True
print("after a web page:", gate("send_mail", {"to": "asha@kaveri.example"}, state))
```

Four properties make this gate good:

1. **At the end stands "no".** What nobody has allowed is forbidden. A new tool does nothing until somebody writes a rule.
2. **It looks at the input**, not only at the name of the tool. 300 is not 50,000.
3. **It knows the past**: how many today, was foreign text read?
4. **"No" comes with a reason**, so that the agent can find another way.

::: trap Filtering commands by text
Many try: "The command line is allowed, but not `rm`." Then comes `find . -delete`, or `python -c "..."`, or `r''m`. A list of forbidden words for a full command line can **always** be got round. Either allow a **short list of complete commands**, or let everything run in a [sandbox](@what-sandbox), where the damage is limited. Best: both.
:::

## The rights of whom?

If Asha gives the agent a task, then it may do at most what **Asha** may do. Not what the agent's own technical account may do. Otherwise Asha asks: "Show me the salaries", and the agent, which can see everything, answers politely. This old mistake is called the "confused deputy". So pass along the person's identity to every tool, and check there. ([Identity](@agent-identity))

::: predict An agent may read files in `project/`. Somebody puts a link into this folder which points to `/etc/passwd`. What does the gate say?
---
`project/link` begins with `project/`: yes. And the wrong file is read. The check looks at the **name**, the operating system opens what is **behind** it. So: resolve the real path first (`os.path.realpath`), then check. Better: a sandbox in which `/etc/passwd` does not exist.
:::

## Asking less, and better

Ask about everything, and people click blindly. ([Approvals](@approvals)) So make the box larger instead of the questions more numerous: in a sandbox without network and without keys, the agent may do **everything** without a question. Only the door has a guard.

::: exercise Write the rules
For an agent that manages calendars: tools `list`, `create`, `move`, `delete`, `invite`. Own calendar and those of colleagues.
---
list: yes for calendars that the person may see. create: yes in the own calendar. move: yes if there are no other participants, otherwise ask. delete: ask, and move into a bin. invite: yes within the company up to 5 people, ask above that or for outsiders. Everything else: no. And a count: at most 20 changes per run.
:::

::: quiz Where does the rule "refunds above 10,000 only in the office" belong?
- [ ] In the system prompt, in bold
- [x] In the gate, and once more in the payment system itself
- [ ] In the description of the tool
---
Two walls. If somebody gets round the harness, the payment system still refuses.
:::

::: recap
- Yes, no, ask: decided by code for each call.
- What is not allowed is forbidden.
- Input and past count as well.
- The agent has at most the rights of the person who asks.
:::
