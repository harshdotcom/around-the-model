---
title: "seccomp: fewer requests at the counter"
lead: The kernel offers several hundred services. An ordinary program needs perhaps sixty. The others are only of interest to attackers. So close those counters.
---
## Why does it help?

Most holes in the kernel are in rarely used corners. Whoever cannot reach a corner cannot use its bug. **seccomp** lets a process say: "From now on, I and all my children may use only these calls." There is no way back.

Docker's standard filter blocks about 44 of more than 300 calls. ([Docker](https://docs.docker.com/engine/security/seccomp/)) [[documented]]

```sketch w=600 h=180 alt="A row of counters. Open, read and write are open. Mount, ptrace, bpf and unshare are closed."
[['read','ok'],['write','ok'],['open','ok'],['fork','ok'],['mount','mut'],['ptrace','mut'],['bpf','mut'],['unshare','mut']].forEach(([t,c],i)=>{box(12+i*73,40,68,70,t,{c,fill:c=='ok'?c:undefined,tc:c=='ok'?'ink':'soft',size:15.5,dash:c=='mut'}); if(c=='mut') cross(44+i*73,128,8); else tick(44+i*73,126,8)}); text(300,24,'the counters of the kernel',{size:18,c:'soft',anchor:'middle'}); text(300,166,'what nobody needs is closed',{size:17,c:'soft',anchor:'middle'})
```

## The simplest form

There is a strict mode with only four calls: read, write, exit, and return from a signal. Everything else ends the program at once. Perfect for something that only calculates.

```python run type
import ctypes, os, signal

EXIT = 60 if os.uname().machine == "x86_64" else 93            # even asking for this would be forbidden later

def try_in_child(name, act):
    pid = os.fork()
    if pid == 0:
        libc = ctypes.CDLL(None)
        libc.prctl(22, 1, 0, 0, 0)                    # PR_SET_SECCOMP, strict
        act(libc)
        libc.syscall(EXIT, 0)                         # the bare exit call
    status = os.waitpid(pid, 0)[1]
    ended = f"killed by {signal.Signals(os.WTERMSIG(status)).name}" if os.WIFSIGNALED(status) else "finished normally"
    print(f"{name:<12}{ended}")

try_in_child("calculate", lambda libc: sum(range(100_000)))
try_in_child("open file", lambda libc: open("/etc/hostname"))
```

## A filter with rules

For ordinary programs, that is too strict. With the second form, you hand the kernel a tiny program that is run **before each call**. It sees the number of the call and its direct inputs, and answers: allow, refuse, or kill. Here is the heart from our [project](@project-box):

```python plain src=box/box.py region=filter
```

You do not have to understand each line. Look at three details, since they show how attackers think:

1. **The first check** asks for the type of processor. The same number means something else on another architecture.
2. **`0x40000000`**: on x86, there is a second, old numbering for the same calls. Whoever forgets it leaves a back door.
3. **`clone3`** is answered with "does not exist". The filter cannot see its inputs, since they lie behind a pointer. So the program falls back to the older `clone`, whose flags can be checked.

```python run use=box
import ctypes, os
from box import filter_calls

pid = os.fork()
if pid == 0:
    filter_calls()
    libc = ctypes.CDLL(None, use_errno=True)
    def shows(name, result): print(f"{name:<22}{'works' if result != -1 else os.strerror(ctypes.get_errno())}")
    shows("read a file", len(open("/etc/hostname").read()))
    shows("new user namespace", libc.unshare(0x10000000))
    shows("mount something", libc.mount(b"x", b"/mnt", b"tmpfs", 0, None))
    shows("watch other processes", libc.ptrace(16, os.getppid(), 0, 0))
    os.sys.stdout.flush(); os._exit(0)
os.waitpid(pid, 0)
```

This program ran as administrator. Nevertheless, it may no longer mount anything.

::: trap Not a sandbox by itself
The kernel's documentation says it clearly: filtering system calls **is not a sandbox**. ([Kernel docs](https://www.kernel.org/doc/Documentation/userspace-api/seccomp_filter.rst)) [[documented]] The filter sees `open`, but not **which** file: the name lies in memory, and a second thread could change it after the check. For files, there are namespaces and [Landlock](@landlock). seccomp makes the attack surface smaller. It is **one** layer.
:::

::: predict List of the forbidden or list of the allowed? Which is safer, and why does our project take the other one?
---
Safer is the list of the **allowed**: new calls in new kernels are automatically closed. But the list then has to fit every program, and libraries change what they use. Then something breaks in a mysterious way. Our project takes the forbidden ones, so that it works everywhere for learning. Docker's profile is technically a list of the allowed with several hundred entries.
:::

::: exercise What should be the answer?
A forbidden call can be answered with "not permitted" or with death. Which when?
---
"Not permitted" when ordinary programs try it by the way and can live without it. Then everything continues. Death when nobody honest would ever do it (wrong architecture, `kexec_load`): then the attempt itself is a sign of attack, and it should raise an **alarm** too.
:::

::: quiz What can seccomp not decide well?
- [ ] Whether a program may call `mount`
- [x] Which file a program opens
- [ ] Whether a program may start new namespaces
---
It sees numbers, not the text behind a pointer.
:::

::: recap
- Fewer counters, fewer holes that can be reached.
- Strict: only calculate. Filter: rules per call.
- No way back, and all children inherit it.
- One layer, not a sandbox by itself.
:::
