---
title: The ladder of walls
lead: "Container, gVisor, small virtual machine, WebAssembly: which is right? The answer lies in one question. What do guest and host still share?"
---
## What do you share?

```sketch w=600 h=270 alt="Four columns. A plain process shares everything. A container shares the kernel. gVisor puts a replacement kernel between. A microVM has its own kernel and shares only the hardware layer."
[['process',14,[['program','heap'],['kernel','mut'],['hardware','soft']]],['container',162,[['program','heap'],['own view','ok'],['kernel','mut'],['hardware','soft']]],['gVisor',310,[['program','heap'],['replacement\nkernel','ok'],['kernel','mut'],['hardware','soft']]],['microVM',458,[['program','heap'],['own kernel','ok'],['VM layer','mut'],['hardware','soft']]]].forEach(([t,x,rows])=>{text(x+64,24,t,{size:18,anchor:'middle'}); let y=36; if(rows.length==3) y=86; rows.forEach(([r,c])=>{box(x,y,128,46,r,{c,fill:c=='soft'?undefined:c,tc:'ink',size:16}); y+=50})}); text(14,262,'red: what guest and host share. A bug THERE breaks the wall',{size:16.5,c:'mut'})
```

| Kind | Shared with the host | Strength | Price |
|---|---|---|---|
| **Container** (runc) | The whole kernel | Good against mistakes, thin against clever strangers | Almost nothing |
| **gVisor** | The kernel, but only a few requests get through; a second one written in Go answers the program | Clearly better | Slower with many system calls, a few things do not run |
| **MicroVM** (Firecracker, Kata) | Only the layer for virtual machines | Strong | Own kernel per guest: a little memory and start time |
| **WebAssembly** | The process that runs it; the guest can call only what is handed in | Strong for small functions | Programs must be compiled for it |

Published figures, for orientation only. They come from different years and machines and **cannot be compared with each other**: Firecracker promises at most 125 milliseconds from start to a running kernel, and up to 5 MiB of additional memory per machine. ([Specification](https://raw.githubusercontent.com/firecracker-microvm/firecracker/main/SPECIFICATION.md)) [[documented]] A complete Docker start was measured at about 570 milliseconds. ([Study](https://arxiv.org/abs/2602.15214)) [[reported]] So "virtual machines are slow" is no longer true in general.

## Who is inside?

```python run type
def wall(whose_code, whose_neighbours, reads_strangers_text):
    """whose_code: 'mine' or 'model' or 'stranger'. Neighbours: whose data lies on the same machine?"""
    if whose_code == "stranger" or (whose_neighbours == "other customers" and whose_code != "mine"):
        return "microVM (or a machine of its own)"
    if whose_code == "model" and reads_strangers_text:
        return "gVisor or microVM"
    if whose_code == "model":
        return "container with all filters, or the sandbox of your system"
    return "ordinary process with few rights"

for case in [("mine", "only me", False), ("model", "only me", False), ("model", "only me", True), ("model", "other customers", False), ("stranger", "other customers", True)]:
    print(f"{str(case):<44} {wall(*case)}")
```

The most important word is **neighbours**. If only your own data lies on the machine, then an escape is bad. If 500 other customers live there, it is a catastrophe.

::: case Several builds in one machine
In October 2026, someone got out of a build process at the cloud provider Railway, because several customers' builds shared one virtual machine. They read a key there and went on. At most 1.85% of the workspaces were affected, according to the company. The repair: **one throwaway machine per build**. ([Railway](https://blog.railway.com/p/incident-report-october-security-incident)) [[reported]]
:::

## Holes appear at every step

In November 2025, three holes in runc, the core of most containers, became public at the same time. ([CNCF](https://www.cncf.io/blog/2025/11/28/runc-container-breakout-vulnerabilities-a-technical-overview/)) [[documented]] Virtual machines have holes as well, only fewer and harder to use. So:

- Install updates of the outermost wall **within days**.
- Two different walls behind each other: a microVM, and inside it seccomp and no rights.
- And have a plan for when it happens: what stands on this machine? How do we notice?

::: predict Does a microVM help against prompt injection?
---
Against the injection itself, not at all. The agent inside is deceived just the same. The wall only limits what the deceived agent can reach. If it has a mail tool with your rights, then the strongest wall in the world is useless: the mail goes through the front door. ([What is not solved](@not-solved))
:::

::: exercise Choose
(a) Your own script that renames photos. (b) A programming agent on your laptop with your own project. (c) A website on which anyone can have Python run. (d) An agent at a bank that evaluates documents sent in by customers.
---
(a) nothing, but have a backup. (b) sandbox of the system or a container, no home folder, network through a list. (c) microVM per visitor, thrown away afterwards, no network. (d) microVM or gVisor per document, no network, results only as fields. In (d) the documents are strangers' text **and** strangers' files that can attack the PDF program.
:::

::: quiz Which question decides on the height of the wall?
- [ ] How large the program is
- [ ] Which programming language is used
- [x] Whose code runs, and whose data lies next to it
---
Your own code beside your own data: low. Strangers' code beside strangers' data: high.
:::

::: recap
- Ask: what do guest and host share? A bug there breaks the wall.
- Container < gVisor < microVM; WebAssembly for small functions.
- The neighbours decide, more than the guest.
- Update quickly, two different walls, a plan for the break.
:::
