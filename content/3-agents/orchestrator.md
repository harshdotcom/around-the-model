---
title: "Pattern: the boss and the helpers"
lead: When nobody knows beforehand which parts the work has, a model divides it while it is running, and gives each part to a helper with a clean desk.
---
## What is new

With [Parallel](@parallel) you, the programmer, had decided: ten contracts, ten calls. Now the question is: "Why are our returns rising in Pune?" Nobody knows which three or eight things must be looked at. An **orchestrator** decides this and briefs **workers**.

```sketch w=600 h=220 alt="An orchestrator writes three briefs. Three workers each have their own clean context and send a short report back. The orchestrator writes the result."
box(220,10,160,54,'orchestrator',{c:'heap',fill:'heap',tc:'ink'}); [['deliveries',20],['customer mails',222],['other cities',424]].forEach(([t,x],i)=>{box(x,140,156,56,t+'\n(own context)',{c:'heap',tc:'ink',size:16}); arrow([260+i*36,68],[x+60,136],{c:'ref'}); arrow([x+100,136],[290+i*36,68],{c:'ok'})}); text(28,96,'long brief down',{size:16.5,c:'ref'}); text(440,96,'short report up',{size:16.5,c:'ok'})
```

The gain is not only speed. Each worker reads perhaps 50 pages and reports half a page. The desk of the orchestrator stays free. Anthropic describes helpers that use tens of thousands of tokens and return 1,000 to 2,000. ([Context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents), 2025) [[reported]]

## The brief decides

A worker knows **nothing** except its brief. "Look into the deliveries" produces nonsense. A good brief has five parts, and your code can insist on them.

```python run type toy
import dataclasses

@dataclasses.dataclass
class Brief:
    goal: str            # which question should be answered?
    known: str           # what is already clear, so that nobody searches again
    limits: str          # what does NOT belong to it
    result: str          # form of the report
    budget: int          # tool calls at most

    def problems(self):
        found = [f"'{f.name}' is empty or too short" for f in dataclasses.fields(self)
                 if f.name != "budget" and len(getattr(self, f.name).split()) < 4]
        return found + (["budget missing"] if self.budget < 1 else [])

bad = Brief("look into deliveries", "", "", "report", 0)
good = Brief(
    goal="Did damage in transport in Pune rise from October to December, and with which carrier?",
    known="Returns rose from 3% to 7%. The product range is unchanged.",
    limits="Only Pune and Mumbai. Do not read customer mails, somebody else does this.",
    result="At most 8 lines: numbers per month and carrier, the source, and what you could not find.",
    budget=12)
for b in (bad, good):
    print(b.problems() or "brief is complete")
```

::: predict Two workers get "look into deliveries" and "look into the carriers". What happens?
---
They do the same work, with slightly different numbers, and the orchestrator now has a contradiction to resolve. Anthropic's team saw precisely this: vague assignments led to doubled work and gaps. ([Multi-agent research](https://www.anthropic.com/engineering/multi-agent-research-system)) [[reported]] The part `limits` is there for that.
:::

## How many helpers?

The same report gives a rule of thumb for research: a simple fact, one agent with 3 to 10 calls. A comparison, 2 to 4 helpers with 10 to 15 calls each. A really large question, more than 10. Write such a rule into the prompt of the orchestrator. Without it, it likes to start eight helpers for a question that needs one search.

## When it fails

- **The parts depend on each other.** If helper B needs the result of A, helpers wait or guess.
- **The bill.** About 15 times the tokens of a chat, by Anthropic's own measurement.
- **Loss on the way up.** The half page leaves something out. So the report should always say where the full material lies.
- **Nobody checks the whole.** Three correct partial reports can give a wrong conclusion together.

::: exercise Write the third brief
For the worker "other cities" in the picture.
---
Goal: "Are returns also rising in other cities with more than 500 orders per month, or only in Pune?" Known: "Pune: from 3% to 7%, October to December." Limits: "Only compare numbers, do not search for reasons." Result: "Table city, share in October, share in December, number of orders. Mark cities with a jump of more than 2 points." Budget: 5.
:::

::: quiz What is the most important advantage of a helper with its own context?
- [ ] It is a better model
- [x] It can read a lot without filling the desk of the orchestrator
- [ ] It needs no checking
---
Only the short report goes back. This is a tool against overfull [contexts](@context-budget), even with a single helper.
:::

::: recap
- A model divides the work at run time, helpers have clean contexts.
- A brief: goal, known, limits, result, budget.
- Good for wide questions with independent parts.
- Expensive, and bad when the parts depend on each other.
:::
