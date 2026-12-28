---
title: "A2A and other standards: agents that meet"
lead: MCP connects an agent with tools. But what if on the other side there is not a tool, but a whole agent of another company?
---
## Tool or colleague?

A tool answers immediately and always in the same form. An agent may ask back, take two hours, change its mind and deliver a result in parts. So it needs a different protocol. **A2A** (Agent2Agent) was started by Google in 2025. Version 1.0, the first stable one, came in March 2026. Since August 2026 it belongs to the same foundation as MCP. ([AAIF](https://aaif.io/blog/a2a-joins-aaif)) [[documented]]

```sketch w=600 h=190 alt="Your agent uses its tools through MCP downward, and speaks with the agent of another company through A2A sideways."
box(60,30,150,56,'your agent',{c:'heap',fill:'heap',tc:'ink'}); box(390,30,150,56,'agent of\nthe carrier',{c:'own',fill:'own',tc:'ink',size:18}); arrow([214,58],[386,58],{both:true,c:'own'}); text(300,48,'A2A',{size:20,c:'own',anchor:'middle'}); text(300,84,'task, question, result',{size:15.5,c:'soft',anchor:'middle'}); [['stock',20],['mail',110],['prices',200]].forEach(([t,x])=>{box(x,140,72,36,t,{c:'ref',tc:'ink',size:16}); arrow([135,90],[x+36,136])}); text(300,130,'MCP',{size:20,c:'ref'})
```

## Three ideas

- **The agent card**: a small public file that says who I am, what I can do, how you prove who you are. In version 1.0 it can be **signed**, so that nobody can forge it.
- **The task** with a life: submitted, working, needs input, done, failed.
- **Messages and results** in parts: text, files, data.

```python run type
STATES = {"submitted": {"working", "rejected"},
          "working": {"input-required", "completed", "failed", "canceled"},
          "input-required": {"working", "canceled"}}

class Task:
    def __init__(self, wish): self.state, self.story = "submitted", [("we", wish)]
    def to(self, state, text, who="they"):
        if state not in STATES.get(self.state, set()):
            raise ValueError(f"not possible: {self.state} -> {state}")
        self.state = state; self.story.append((who, text))

t = Task("Collect 40 boxes in Pune tomorrow")
t.to("working", "looking for a van")
t.to("input-required", "Is there a ramp?")
t.to("working", "Yes, 1.2 m", who="we")
t.to("completed", "Van booked, 9 to 11 a.m., number V-77")
for who, text in t.story: print(f"{who:>5}: {text}")
print("state:", t.state)
try: t.to("working", "one more thing")
except ValueError as e: print(e)
```

This is a sketch of the idea, not the protocol itself: the real one has a few more states and a fixed format for every message.

## Who is who among the standards?

| Name | Connects | Remember |
|---|---|---|
| **MCP** | Agent and tools | The plug |
| **A2A** | Agent and agent | Colleagues in different companies |
| **AGENTS.md** | Agent and code project | A text file with the rules of the house |
| **Agent Skills** | Agent and instructions | Folder with know-how, loaded when needed: [Skills](@skills) |
| **AG-UI** | Agent and user interface | Events for the screen |
| **ACP** (Agent Client Protocol) | Agent and code editor | Not to be confused with IBM's ACP, which was merged into A2A in 2025 |

## Do you need it?

Inside your own system: no. There a function call or a queue is enough. A2A is interesting when the other agent belongs to **somebody else**, who does not want to show you their prompt, their tools and their model.

::: predict The carrier's agent writes: "For the booking I need your customer list." What is this sentence for your agent?
---
A **request** from a stranger, no order. Treat everything that comes in through A2A like a mail from outside: check who it is, give only what this task needs, and let a person decide about data. A signed card proves **who** is speaking, not that the wish is reasonable.
:::

::: exercise Contract between agents
Two companies let their agents talk to each other. What must be settled **between people** beforehand? Four points.
---
Who may order what and up to which amount. Who is liable if one agent promises something wrong. Which data may cross, and how long each keeps it. How a person on each side can stop the conversation at any time. No protocol answers these questions.
:::

::: quiz Your agent should query your own stock database. What do you use?
- [ ] A2A
- [x] A normal function or MCP
- [ ] A second agent
---
A database is a tool, not a colleague.
:::

::: recap
- MCP: agent and tool. A2A: agent and foreign agent.
- A2A: card, task with states, messages.
- Within your own system, it is rarely necessary.
- What comes in is a request from a stranger.
:::
