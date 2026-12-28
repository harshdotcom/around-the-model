---
title: The line in the operating system
lead: No program can open a file. Not one. It can only ask the kernel to do it. Once you have understood this counter, you understand every sandbox.
---
## Two worlds

The processor knows (at least) two modes:

- **User mode**: here run all programs. They can calculate and use **their own** memory. Nothing else.
- **Kernel mode**: here runs the core of the operating system. It can do everything: disk, network, all memory.

If a program wants something from the world, it must go to the counter: a **system call**, "syscall" for short. "Please open this file." The kernel checks and answers with yes or no.

```sketch w=600 h=230 alt="Above the line are programs, below it the kernel and the hardware. The only way across is a system call. At this counter, all checks take place."
[['Python',30],['browser',150],['agent',270]].forEach(([t,x])=>box(x,20,100,44,t,{c:'heap',fill:t=='agent'?'heap':undefined,tc:'ink',size:18})); line(10,104,590,104,{c:'mut',sw:3.4}); text(590,124,'the line',{size:17,c:'mut',anchor:'end'}); [80,200,320].forEach(x=>arrow([x,68],[x,138],{c:'ref',both:true})); text(400,64,'open, write, connect,',{size:16.5,c:'ref'}); text(400,82,'run a program ...',{size:16.5,c:'ref'}); box(30,142,340,36,'kernel: checks every request',{c:'ok',fill:'ok',tc:'ink',size:18}); box(30,186,340,32,'disk, network, memory, screen',{c:'soft',tc:'ink',size:16}); text(400,166,'every sandbox',{size:17,c:'ok'}); text(400,188,'stands HERE',{size:17,c:'ok'})
```

## Look at the counter

With the tool `strace`, you can watch a program at the counter. (On Ubuntu: `sudo apt install strace`.)

```sh run vary
$ strace -e trace=openat,write,socket,connect -o log.txt python3 -c "open('note.txt','w').write('hi')"
$ tail -3 log.txt
$ strace -c -o count.txt python3 -c "open('note.txt','w').write('hi')"; tail -1 count.txt
```

Read the second-last line of the log as a sentence: "write into number 3 the text `hi`, 2 characters", and the kernel answers "2 written". One line of Python, but hundreds of calls until Python has started. A program can do nothing in the world without them.

You can also go to the counter yourself, past Python's functions:

```python run type
import ctypes, os, platform

libc = ctypes.CDLL(None, use_errno=True)
arm = platform.machine() == "aarch64"
WRITE, GETPID, MKDIR = (64, 172, 34) if arm else (1, 39, 258)      # each call has a number, and on ARM another one

print("my number is", libc.syscall(GETPID) == os.getpid() and "the same as os.getpid()", flush=True)
text = b"straight to the kernel\n"
libc.syscall(WRITE, 1, text, len(text))
result = libc.syscall(MKDIR, -100, b"/sys/mine", 0o755)
print("a folder in /sys?", result, "->", os.strerror(ctypes.get_errno()))
```

The last line is a "no" from the kernel: the answer is -1 and a reason. That is all that ever happens when something is forbidden.

## Why this matters for you

Whatever a program **writes about itself**, whatever language, whatever tricks: in the end, it needs a syscall to do anything. So a check **at this place** cannot be avoided. A check in Python (`if "rm" in command`) can.

There are only a few places where one can put the wall:

1. **Before the counter**: what is the program able to name at all? If a file does not exist in its world, it cannot ask for it. (Namespaces)
2. **At the counter**: which requests are accepted at all? (seccomp, Landlock)
3. **Another counter**: the program speaks with a replacement kernel (gVisor), or with its own kernel in a virtual machine. ([Isolation ladder](@isolation-ladder))

::: predict What happens if the kernel itself has a bug?
---
Then the counter falls. All programs in all containers on this machine share **one** kernel. In May 2026 a bug was published with which an ordinary user could become administrator. ([Red Hat](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-43284.json)) [[documented]] This is the reason for walls of the third kind, and for quick updates.
:::

::: exercise Count along
Which system calls does a program need at least that (a) only calculates and prints a number, (b) fetches a web page?
---
(a) `write` to print and `exit` to end. Almost nothing, and so one can lock up a calculating program very tightly. (b) In addition `socket`, `connect`, `send`, `recv`, and for the name look-up reading `/etc/resolv.conf` and another `socket`. This shows: the narrower the task, the tighter the box can be.
:::

::: quiz Why can no program get around a check in the kernel, as long as the kernel has no bug?
- [ ] Because the kernel knows all programs
- [x] Because every effect on the world has to go through a system call
- [ ] Because programs are honest
---
Calculating is free. Acting goes through the counter.
:::

::: recap
- Programs calculate. Only the kernel acts.
- System calls are the only way across the line.
- Walls stand before, at, or in place of this counter.
- Whoever shares a kernel shares its bugs.
:::
