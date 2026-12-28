---
title: Looking at real sandboxes
lead: "\"We have a sandbox\" is written everywhere. With three questions, you find out in five minutes what that means."
---
## Three questions

1. Is it **on** by default?
2. Is the **network** closed by default?
3. What runs **outside** it?

The third is the best. Often, only the command line is in the sandbox, while the agent itself, its extensions and its file tools run outside.

## Programming agents on your computer

As described in the makers' documentation, read on 28 December 2026. These things change within weeks, so check again.

| Tool | On by default? | Network by default | Built with |
|---|---|---|---|
| **OpenAI Codex** | Yes | Closed | macOS: Seatbelt. Linux: bubblewrap, seccomp. ([Codex](https://openai.com/index/inside-the-codex-sandbox/)) |
| **Claude Code** | No, switch on with `/sandbox` | New addresses ask | Seatbelt; bubblewrap. ([Docs](https://code.claude.com/docs/en/sandboxing)) |
| **Cursor** | Depends on the mode | Closed, plus a list | Seatbelt; Landlock and seccomp. ([Cursor](https://cursor.com/blog/agent-sandboxing)) |
| **Gemini CLI** | No | Open in the standard profile on macOS | Seatbelt, Docker, gVisor and others. ([Docs](https://geminicli.com/docs/cli/sandbox/)) |
| **VS Code agent** | No | Open, unless you set rules | macOS, Linux, WSL2. ([Docs](https://code.visualstudio.com/docs/agents/run/agent-sandboxing)) |

[[documented]] Claude Code's documentation says openly that its sandbox is not a security boundary, and recommends a container or a virtual machine for this. That is honest. It is a protection against **accidents**, not against a determined attacker.

## Rented sandboxes

For agents on servers, there are services that provide a fresh machine per run.

| Service | Wall, as stated | Network by default |
|---|---|---|
| E2B | Firecracker microVM ([source](https://raw.githubusercontent.com/e2b-dev/infra/main/README.md)) | Open ([source](https://docs.e2b.dev/network/internet-access)) |
| Modal | gVisor, or microVM ([source](https://modal.com/docs/guide/sandbox-security-and-isolation)) | Open ([source](https://modal.com/docs/guide/sandbox-networking)) |
| Vercel Sandbox | Firecracker microVM ([source](https://vercel.com/docs/sandbox/concepts/security)) | Open ([source](https://vercel.com/docs/sandbox/concepts/firewall)) |
| Azure Container Apps Sandboxes | MicroVM | Open without a rule ([source](https://learn.microsoft.com/en-us/azure/container-apps/sandboxes-overview)) |
| GKE Agent Sandbox | gVisor, or Kata | Closed ([source](https://cloud.google.com/blog/products/containers-kubernetes/bringing-you-agent-sandbox-on-gke-and-agent-substrate)) |

[[documented]] Do you see the pattern?

```sketch w=600 h=170 alt="A house with thick walls and an open front door."
box(180,44,220,110,'',{c:'ok',sw:5}); text(290,74,'very thick walls',{size:18,c:'ok',anchor:'middle'}); box(270,96,46,56,'',{c:'mut',dash:true}); arrow([293,126],[470,126],{c:'mut'}); text(476,132,'open door',{size:19,c:'mut'}); text(20,90,'most rented\nsandboxes in\nthe basic setting',{size:16.5,c:'soft'})
```

The walls are excellent, and the front door is open. This is convenient for beginners. **You** have to close it.

## Compare for yourself

```python run type
WEIGHTS = {"network closed": 3, "own kernel": 3, "keys stay outside": 2, "throwaway": 2, "log of connections": 1}      # change them for your case

options = {   # invented examples: fill in what you find in the documentation
    "container, basic setting": {"throwaway"},
    "container, set up well": {"network closed", "keys stay outside", "throwaway", "log of connections"},
    "microVM, basic setting": {"own kernel", "throwaway"},
    "microVM, set up well": set(WEIGHTS)}

points = lambda has: sum(WEIGHTS[x] for x in has)
for name, has in sorted(options.items(), key=lambda x: -points(x[1])):
    print(f"{points(has):>3}  {name:<26} missing: {', '.join(x for x in WEIGHTS if x not in has) or 'nothing'}")
```

With these weights, a container that is set up well beats a microVM in the basic setting.

## Do we need it at all, if it asks each time?

Fewer questions are the second gain. Anthropic reports 84% fewer confirmations with the sandbox inside the company, and Cursor about 40% fewer interruptions. ([Anthropic](https://anthropic.com/engineering/claude-code-sandboxing), [Cursor](https://cursor.com/blog/agent-sandboxing)) [[reported]] A closed box makes the agent **freer**, not less free.

::: predict A tool says: "Commands run in the sandbox. Extensions run normally." Where is the weak place?
---
The extensions, of course: they have all your rights. And files that the agent writes in the sandbox and an extension outside later reads or runs. This way, sandboxes of several programming agents were got round by researchers in 2026. ([Pillar Security](https://www.pillar.security/blog/the-week-of-sandbox-escapes)) [[reported]]
:::

::: exercise Your tool
Take the agent program that you use. Answer the three questions **with a test**, not only from the documentation. ([Test your sandbox](@test-sandbox))
---
For example: let it fetch `https://example.com`, list your home folder, and create an empty file there. Note for each: went through, was asked, was refused. Then the same via an extension. The result often differs from what you expected.
:::

::: quiz Which question says the most about a sandbox?
- [ ] How fast does it start?
- [ ] Which technology is it built with?
- [x] What runs outside it?
---
The technology is almost always good. The gap lies beside it.
:::

::: recap
- On by default? Network closed? What is outside?
- Thick walls, open door: the usual basic setting.
- Good setup beats good technology.
- A closed box allows more freedom inside.
:::
