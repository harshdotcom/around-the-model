---
title: What a sandbox is
lead: "Children may dig, build and destroy in the sandbox as they like. Nothing gets into the living room. For programs, the idea is exactly the same, and now you will build it."
---
## A room with rules

A **sandbox** is a surrounding in which a program may run without being able to do harm outside. It does not check whether the program is good. It makes sure that it does not matter.

Five questions describe every sandbox in the world:

```sketch w=600 h=240 alt="A box with five labels: what does it see, how much can it use, what may it ask the kernel, where may it go, and what is left afterwards."
box(190,60,220,120,'any program,\neven a malicious one',{c:'ok',sw:4,tc:'ink',size:18}); [['1 what does it SEE?',8,24],['2 how much can it USE?',8,214],['3 what may it ASK?',420,24],['4 where can it GO?',420,214]].forEach(([t,x,y])=>text(x,y,t,{size:17.5,c:'ref'})); text(300,214,'5 what is LEFT?',{size:17.5,c:'own',anchor:'middle'}); arrow([110,34],[186,72],{c:'dim'}); arrow([110,200],[186,170],{c:'dim'}); arrow([490,34],[414,72],{c:'dim'}); arrow([490,200],[414,170],{c:'dim'}); arrow([300,198],[300,184],{c:'dim'})
```

| Question | Linux building block | Lesson |
|---|---|---|
| 1. What does it see? | Namespaces, own file tree | [Namespaces](@namespaces) |
| 2. How much can it use? | cgroups, limits | [Limits](@resource-limits) |
| 3. What may it ask the kernel for? | seccomp, Landlock | [Call filter](@syscall-filter), [Landlock](@landlock) |
| 4. Where can it go? | Network, proxy | [Egress](@egress) |
| 5. What is left afterwards? | Throw-away storage | [Own container](@own-container) |

## Why Linux?

Because almost every sandbox for agents runs on Linux, even those on your Mac: Docker Desktop starts a small Linux machine in the background. The building blocks exist in other systems too, under other names: Seatbelt on macOS, AppContainer on Windows.

## The first test

Let us see what an ordinary program can do. **No** sandbox yet.

```python run type vary
import os, pathlib, socket, getpass

print("I am", getpass.getuser(), "and can see", len([p for p in os.listdir("/proc") if p.isdigit()]) if os.path.isdir("/proc") else "all", "processes")
home = pathlib.Path.home()
print("files and folders in the home folder:", sum(1 for _ in home.iterdir()))
print("can read my shell history or keys:", any((home / n).exists() for n in [".ssh", ".bash_history", ".zsh_history", ".aws", ".config"]))
print("environment variables:", len(os.environ), "| with KEY or TOKEN in the name:", sum("KEY" in k or "TOKEN" in k for k in os.environ))
s = socket.socket(); s.bind(("127.0.0.1", 0)); print("can open network doors:", s.getsockname()[1] > 0)
```

Run this on your own computer. Every program you start sees that. Every package you install, every test, and every command that an agent proposes.

## A workshop for the next lessons

The next lessons need Linux. On a Mac, you get it with a free tool such as [Lima](https://github.com/lima-vm/lima), which starts a small Linux machine:

```sh plain
brew install lima
limactl start          # download and start, takes a few minutes the first time
lima uname -a          # run one command in it
lima                   # or go in
```

> These commands come from Lima's own guide, and were **not run here**. The Linux examples that follow were run on a Linux machine with kernel 6.18.

In the Linux machine, take `sudo` in front of commands if you see "Operation not permitted". There, you can destroy nothing important. The whole machine is itself a sandbox: check, though, which folders of your Mac are shared with it.

::: predict Is a virtual machine that can write into your home folder a sandbox?
---
For the rest of the system, yes. For everything in the home folder, no. A sandbox is as good as its **largest opening**. So the first question is always: what have I passed in? A shared folder, a key, a network, a socket.
:::

## What it is not

A sandbox does not make a bad answer good. It does not recognise lies. And it does not protect what you **put inside**: the code in the work folder can be destroyed, a key inside can be stolen. More on this in [What is not solved](@not-solved).

::: exercise Everyday sandboxes
Name three sandboxes that you use every day without noticing.
---
Every tab of your browser: a web page cannot read your files. Every app on your phone: it has to ask for photos and location. A guest account. Or outside computers: a hotel room card that opens only your door, and only until 11 a.m. on the day you leave.
:::

::: quiz What does a sandbox decide?
- [ ] Whether a program is good or bad
- [x] What a program can reach, no matter what it intends
- [ ] How fast a program runs
---
This is why it works against mistakes, attacks and unknown things alike.
:::

::: recap
- A room in which anything may happen, because nothing gets out.
- See, use, ask, go, what is left: five questions.
- An ordinary program can do everything that you can.
- As good as the largest opening.
:::
