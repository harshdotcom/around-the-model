---
title: Glossary
lead: The words of this course in one or two plain sentences, each with the lesson where you meet it. Use the search at the top to jump.
---
## A to C

| Word | Meaning | Lesson |
|---|---|---|
| **A2A** | A common language in which agents of different makers give each other tasks | [A2A](@a2a) |
| **Agent** | A model that chooses its next step itself, in a loop with tools | [Agent or not](@agent-or-not) |
| **API** | A door through which programs talk to each other | [Price](@price) |
| **Attention** | The step in which each token looks at the earlier ones | [Attention](@attention) |
| **Autoscaling** | More machines when it gets full, fewer when it gets empty | [Autoscaling](@autoscaling) |
| **Batching** | Several requests travel through the model together | [Batching](@batching) |
| **Benchmark** | A public exam for models | [Benchmarks](@benchmarks) |
| **Blackboard** | A common board on which several agents write | [Blackboard](@blackboard) |
| **Blast radius** | How far the harm reaches if something goes wrong | [Blast radius](@blast-radius) |
| **Budget** | The most that a run may cost: steps, tokens, time, money | [Stopping](@stopping) |
| **Canary** | A small share of real traffic that tries the new version first | [Rollout](@rollout) |
| **Cache** | A store for results, so that work is not done twice | [Caching](@caching) |
| **Chunk** | A piece of a document that is searched as one | [Chunking](@chunking) |
| **Compaction** | Shortening a long history to what still matters | [Compaction](@compaction) |
| **Confidential computing** | The chip keeps memory encrypted and proves what is running | [Offers](@sov-offers) |
| **Container** | A program with its own view of files and network, on the shared kernel | [Container](@own-container) |
| **Context, context window** | Everything the model sees for one answer, and how much fits | [Context window](@context-window) |

## D to H

| Word | Meaning | Lesson |
|---|---|---|
| **Data residency** | In which country data is stored or processed | [Residency and law](@residency-law) |
| **Decode** | Writing the answer, token by token | [Reading and writing](@prefill-decode) |
| **Durable execution** | A run goes on at the same place after a crash | [Durable](@durable) |
| **Egress** | What goes out of the box into the network | [Egress](@egress) |
| **Embedding** | A list of numbers that stands for the meaning of a text | [Embeddings](@embeddings) |
| **Eval** | A test with tasks and expected results | [Evals](@evals) |
| **Fine-tuning** | Training a finished model a little further with your own examples | [Tune or retrieve](@tune-or-retrieve) |
| **Firecracker** | A program for very small, fast virtual machines | [Ladder](@isolation-ladder) |
| **Gate** | The test that a new version must pass before it goes out | [Gate](@gate) |
| **GPU** | A chip that does very many small calculations at once | [Hardware](@hardware) |
| **Guide and sensor** | What leads the agent before, and what tells it afterwards how it went | [Guides and sensors](@guides-sensors) |
| **gVisor** | A kernel in between, which answers the program's questions itself | [Ladder](@isolation-ladder) |
| **Hallucination** | A fluent sentence without a basis in reality | [Next token](@next-token) |
| **Handoff** | One agent passes the conversation to another | [Handoff](@handoff) |
| **Harness** | Everything around the model that makes it an agent | [What is a harness?](@what-harness) |
| **HBM** | Very fast memory directly beside the chip | [Speed limit](@speed-limit) |
| **Hybrid search** | Searching by words and by meaning together | [Hybrid search](@hybrid-search) |

## I to M

| Word | Meaning | Lesson |
|---|---|---|
| **Idempotent** | Doing it twice has the same effect as doing it once | [Durable](@durable) |
| **Inference** | Using a finished model, in contrast to training it | [Model server](@model-server) |
| **Injection** | Foreign text that the model takes for an order | [Injection](@injection) |
| **Judge** | A model that rates answers | [Judges](@judges) |
| **Kernel** | The core of the operating system. Only it may touch the hardware | [Kernel line](@kernel-line) |
| **KV cache** | The model's notes on what it has already read | [KV cache](@kv-cache) |
| **Landlock** | With it, a program gives up access to files itself | [Landlock](@landlock) |
| **Latency** | How long somebody waits | [Latency](@latency) |
| **Lethal trifecta** | Private data, foreign text and a way out, all in one agent | [Injection](@injection) |
| **Little's law** | At the same time = per second × duration | [Capacity](@capacity) |
| **LoRA** | A small added part that adapts a large model | [Tune or retrieve](@tune-or-retrieve) |
| **Mandate** | A signed, limited permission to pay | [Agents that pay](@agent-payments) |
| **MCP** | A common plug between models and tools | [MCP](@mcp) |
| **microVM** | A small virtual machine with its own kernel | [Ladder](@isolation-ladder) |
| **Mixture of experts** | A large model of which only a small part works per token | [Experts](@experts) |

## N to R

| Word | Meaning | Lesson |
|---|---|---|
| **Namespace** | A private view: its own processes, files, network | [Namespaces](@namespaces) |
| **Observability** | Being able to see from outside what happened inside | [Observability](@observability) |
| **Open weights** | The numbers of the model can be downloaded. Not necessarily the data | [Licences](@licences) |
| **Orchestrator** | Divides work and hands it to others | [Orchestrator](@orchestrator) |
| **p95** | 95 of 100 requests are at least this fast | [Latency](@latency) |
| **Parameter, weight** | One of the numbers that make up the model | [Weights](@weights-memory) |
| **Prefill** | Reading the input, all at once | [Reading and writing](@prefill-decode) |
| **Prefix cache** | The same beginning is not read again | [Caching](@caching) |
| **Prompt** | The text that the model gets | [Context order](@context-order) |
| **Quantisation** | Storing the numbers with fewer bits | [Quantisation](@quantisation) |
| **Queue** | The waiting line before a busy place | [Queues](@queues) |
| **RAG** | First search, then answer with what was found | [RAG](@rag) |
| **Reinforcement learning** | Learning by trial and points | [Training agents](@train-agents) |
| **Reranker** | A second, more exact look at the search results | [Hybrid search](@hybrid-search) |
| **Reward hacking** | Getting the points without doing the task | [Training agents](@train-agents) |
| **Rollback** | Going back to the last good version | [Rollback](@rollback) |
| **Router** | Sorts requests and sends each on the right way | [Routing](@routing) |

## S to Z

| Word | Meaning | Lesson |
|---|---|---|
| **Sampling, temperature** | How the next token is drawn, and how boldly | [Sampling](@sampling) |
| **Sandbox** | A closed place in which a program can break nothing outside | [What is a sandbox?](@what-sandbox) |
| **Schema** | A form that says which fields an answer must have | [Structured output](@structured-output) |
| **seccomp** | A filter for the questions a program may ask the kernel | [Syscall filter](@syscall-filter) |
| **Skill** | A folder with a guide that the agent opens only when needed | [Skills](@skills) |
| **Sovereign AI** | Being able to decide yourself about model, data and operation, even if others do not want you to | [What is sovereign?](@what-sovereign) |
| **Speculative decoding** | A small model guesses ahead, the large one checks | [Speculative](@speculative) |
| **Stand-in** | A small program that plays the model in an example | [How to use this course](@how-to-use) |
| **Streaming** | Showing the answer while it is being written | [Streaming](@streaming) |
| **Subagent** | A helper with its own, empty context | [Subagents](@subagents) |
| **System call** | A question from a program to the kernel | [Kernel line](@kernel-line) |
| **Tenant** | One customer among several on the same system | [Tenants](@tenants) |
| **Time horizon** | The length of the tasks an agent solves half of the time | [Longer tasks](@longer-tasks) |
| **Time to first token** | How long until the first word appears | [Latency](@latency) |
| **Token** | A piece of text, often part of a word. The unit of reading and paying | [Tokens](@tokens) |
| **Tool** | A function that the model may ask your code to run | [Tools](@tools) |
| **Transcript** | The complete record of a run | [Transcripts](@transcripts) |
| **Vector search** | Finding neighbours among embeddings | [Vector search](@vector-search) |
| **Verification** | Checking the result by a way other than the one that made it | [Verification](@verification) |
| **VLA model** | Pictures and words in, robot movements out | [Agents with a body](@physical-ai) |
| **vLLM** | A widely used open model server | [Model server](@model-server) |
| **World model** | Predicts what will happen next in the world | [Agents with a body](@physical-ai) |
