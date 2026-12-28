---
title: Pattern finder
lead: Look up what your task looks like, and see what to try first, what it costs and how it breaks.
---
## Start here

Answer the questions from top to bottom. Take the **first** yes.

| Question | Then try |
|---|---|
| Can ordinary code or a search field do it? | No model at all. [When not to use an agent](@agent-or-not) |
| Is one call with good context enough? | [One call](@reference-design), perhaps with [search](@rag) |
| Do you know all the steps beforehand? | [Chain](@chaining) |
| Are there clearly different kinds of request? | [Router](@routing) |
| Can parts be done without knowing each other? | [Parallel](@parallel) |
| Is it unknown how many steps are needed? | [Single loop with tools](@agent-loop) |
| Is a first draft easy to criticise and improve? | [Judge loop](@evaluator-loop) |
| Does one loop no longer hold everything? | [Orchestrator and workers](@orchestrator) |

## The eleven patterns

| Pattern | Good for | Cost against one call | How it fails | First protection |
|---|---|---|---|---|
| **[Chain](@chaining)** | Known steps, such as extract, check, write | 2 to 5 times | An early mistake runs through to the end | A check in code between the steps |
| **[Router](@routing)** | Several kinds of request, different prices | Often **less** | Wrong drawer, answer is confidently off | A drawer "unsure", measure the confusion |
| **[Parallel](@parallel)** | Many documents, or voting | Number of parts | Parts contradict each other; one is missing | Count the parts, state gaps |
| **[Single loop](@agent-loop)** | Unknown number of steps | 5 to 50 times | Goes round in circles, forgets the goal | Step limit, budget, repeat detector |
| **[Judge loop](@evaluator-loop)** | Texts and code with clear criteria | 2 to 6 times | The judge praises everything, or never ends | Judge with facts or tests, at most 3 rounds |
| **[Plan first](@plan-execute)** | Long tasks with dependencies | 3 to 20 times | Holds on to a plan that is out of date | Look at the plan again after each step |
| **[Orchestrator](@orchestrator)** | Broad search, separable parts | 5 to 20 times | Vague orders, double work | Order with goal, limit, format of the result |
| **[Handoff](@handoff)** | Conversation changes the subject area | A little more | Context is lost, ping-pong | Handover card, limit on passes |
| **[Blackboard](@blackboard)** | Several specialists on one picture | Hard to foresee | Nobody feels responsible for the end | One moderator, a clear end |
| **[Person in the loop](@human-loop)** | Money, people, things that cannot be undone | Waiting time | Everything is waved through | Ask rarely, show the effect |
| **[Event-driven](@event-agents)** | Mail, alarms, nightly work | Per event | Double events, avalanches | Memory of event numbers, limit per hour |

The figures are orders of magnitude from the examples in this course, not measured values of your system. Measure: [Agent cost](@agent-cost).

## Which wall for which agent?

| The agent ... | At least | Lesson |
|---|---|---|
| only reads your own documents | Rights of the asking user | [Identity](@agent-identity) |
| reads texts by strangers | In addition: no secret, no way out to the internet | [Injection](@injection) |
| runs code that it has written | Box with limits, no network | [Our box](@project-box) |
| runs code by strangers, for many customers | gVisor or a small virtual machine for each customer | [Ladder](@isolation-ladder) |
| changes something in the world | A stop before what cannot be undone | [Approvals](@approvals) |
| pays | A signed limit; the person presses the button | [Agents that pay](@agent-payments) |

## Rent, share or own?

| Situation | First choice | Lesson |
|---|---|---|
| Trying out, small quantity | Rented model | [API or own](@api-or-own) |
| Personal data, no special law | Rented, processed in your region, names replaced | [Four designs](@sov-designs) |
| Law or secrecy demand your own control | Open model at a national provider or on your own machines | [When to deploy](@when-deploy) |
| Steady high load, small model is enough | Own operation can be cheaper | [What it costs](@sov-cost) |
| No good open model for the task | Make the task smaller, or wait | [When to deploy](@when-deploy) |

## Symptom, cause, remedy

| What you see | Look here first |
|---|---|
| Answers become worse during a long conversation | [Context budget](@context-budget), [Compaction](@compaction) |
| The first word takes long | [Latency](@latency), [Caching](@caching) |
| It gets slower with many users | [Queues](@queues), [Load test](@load-test) |
| Good answers, but wrong sources | [Chunking](@chunking), [Hybrid search](@hybrid-search) |
| The agent calls the wrong tool | [Tool design](@tool-design) |
| The agent claims success, but nothing happened | [Verification](@verification) |
| The bill explodes | [Stopping](@stopping), [Agent cost](@agent-cost) |
| It was better yesterday | [Versions](@versions), [Monitoring](@monitoring) |
| Out of memory on the graphics card | [KV cache](@kv-cache), [Sizing](@sizing) |
| Something was sent to the wrong address | [Stop button](@stop-button), then [Egress](@egress) |
