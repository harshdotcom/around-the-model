---
title: "Landlock: locking yourself in"
lead: Until a few years ago, only the administrator could build walls. With Landlock, any program can take away its own rights before it does something risky.
---
## The idea

You have to open a bag from a stranger. Before that, you lock your valuables in a safe **and throw the key away**. Whatever jumps out of the bag, it will not get at them. And neither will you, until you leave the room.

**Landlock** has been in Linux since version 5.13 (2021). A process says: "From now on, only these folders, with these rights." This holds for itself and all its children, needs no administrator, and cannot be taken back. ([man page](https://man7.org/linux/man-pages/man7/landlock.7.html)) [[documented]]

```sketch w=600 h=190 alt="A process first has access to everything. After it has locked itself in, only two folders are left: one to read, one to write."
box(14,30,230,130,'',{c:'soft'}); text(26,52,'before: everything I may',{size:16.5,c:'soft'}); ['/home','/etc','/work','/usr'].forEach((t,i)=>box(28+(i%2)*104,66+Math.floor(i/2)*44,94,36,t,{c:'own',tc:'ink',size:16})); arrow([252,95],[330,95],{c:'ok'}); lock(291,70); box(340,30,240,130,'',{c:'ok',sw:3}); text(352,52,'after: only what I need',{size:16.5,c:'ok'}); box(354,66,104,36,'/usr: read',{c:'ref',tc:'ink',size:15.5}); box(466,66,104,36,'/work: write',{c:'own',fill:'own',tc:'ink',size:15.5}); text(354,136,'the rest: no longer possible',{size:15.5,c:'soft'})
```

## By hand

Python has no ready-made function for it, but three system calls are enough: make a set of rules, add rules, switch on.

```python run type
import ctypes, os, pathlib, struct

libc = ctypes.CDLL(None, use_errno=True)
CREATE, ADD, RESTRICT = 444, 445, 446                       # the same numbers on Intel and ARM
version = libc.syscall(CREATE, None, 0, 1)
print("Landlock available:", version >= 1, flush=True)

RUN, WRITE, READ, LIST = 1, 2, 4, 8
ALL = (1 << 13) - 1                                          # the 13 file rights of the first version

def only(rules):
    ruleset = libc.syscall(CREATE, struct.pack("Q", ALL), 8, 0)       # everything that is not allowed below is forbidden
    for path, rights in rules.items():
        fd = os.open(path, os.O_PATH)
        libc.syscall(ADD, ruleset, 1, struct.pack("=Qi", rights, fd), 0); os.close(fd)
    libc.prctl(38, 1, 0, 0, 0)                               # nobody may gain new rights from here on
    if libc.syscall(RESTRICT, ruleset, 0): raise OSError(ctypes.get_errno(), "landlock")

pathlib.Path("work").mkdir(); pathlib.Path("private.txt").write_text("my key")
if os.fork() == 0:
    only({"/usr": READ | LIST | RUN, "work": ALL})
    def attempt(name, f):
        try: f(); print(f"{name:<28}works")
        except OSError as e: print(f"{name:<28}{e.strerror}")
    attempt("write in work", lambda: open("work/a.txt", "w").write("ok"))
    attempt("read private.txt", lambda: open("private.txt").read())
    attempt("read /etc/hostname", lambda: open("/etc/hostname").read())
    attempt("go round by a link", lambda: (os.symlink("../private.txt", "work/link"), open("work/link").read()))
    os.sys.stdout.flush(); os._exit(0)
os.wait()
```

The way round by a link does not work. Landlock looks at the **real** file, not at its name. Remember the trouble with paths in [Permissions](@permissions): here the kernel solves it.

## What it cannot do

- Some things stay possible: finding out whether a file exists and how large it is, for example.
- Network rules are by **port** number, not by address. "Only 443" means: the whole internet over 443.
- Files that are **already open** stay usable.
- On older kernels, parts are missing. So the program has to ask for the version and say clearly when a wall is not standing.

## Who uses it?

The programming environment Cursor uses Landlock together with seccomp on Linux for the commands of its agent. OpenAI's Codex and Claude Code build with **bubblewrap**, a small tool that combines namespaces. On the Mac, all three use Apple's Seatbelt. ([Cursor](https://cursor.com/blog/agent-sandboxing), [Codex](https://openai.com/index/inside-the-codex-sandbox/), [Claude Code](https://code.claude.com/docs/en/sandboxing)) [[documented]] So the same blocks you are learning here are in the tools you may be using.

::: predict Your harness locks **itself** in with Landlock and then starts the agent's commands. What have you overlooked?
---
The harness now can no longer write its own log either, if it lies outside. So do it in the **child**, after `fork` and before the start of the foreign program. Then the harness remains free and the command is locked in. This order (fork, restrict, start) is found in every sandbox.
:::

::: exercise Which rules?
A program converts pictures: reads from `/in`, writes to `/out`, uses libraries. Write the rules.
---
`/usr` (and `/lib`): read, list, run. `/in`: read, list. `/out`: everything. Nothing else, no home folder, no `/tmp` or an own one. Plus no network. If a prepared picture exploits a bug in the library, it can only make ugly pictures.
:::

::: quiz What is special about Landlock?
- [ ] It is faster than all other methods
- [x] An ordinary program can restrict itself, without an administrator and without a way back
- [ ] It replaces virtual machines
---
"Without a way back" is the decisive half: even hijacked code can no longer undo it.
:::

::: recap
- A process gives up rights before it does something risky.
- Rules per folder. What is not mentioned is forbidden.
- It checks the real file, not the name.
- Fork, restrict, start.
:::
