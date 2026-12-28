---
title: Limits for greed
lead: Three lines of Python can bring a computer to a standstill. No theft, no break-in, just too much of everything. The remedy is as old as computers in universities.
---
## Four ways to eat everything

- **Processor**: an endless loop.
- **Memory**: a list that grows and grows.
- **Processes**: each starts two new ones, and these start two each.
- **Disk**: a log file without an end.

For an agent, this happens by mistake every day. `while True` with a forgotten exit is enough.

## Limits for one process

The old tool is `setrlimit`: limits that a process takes along to its children, and that it can only **lower**.

```python run type
import resource, subprocess, sys

def limited():
    """Runs in the child, just before the foreign program starts."""
    resource.setrlimit(resource.RLIMIT_CPU, (1, 1))                       # 1 second of computing time
    resource.setrlimit(resource.RLIMIT_AS, (300 << 20, 300 << 20))        # 300 MB of memory
    resource.setrlimit(resource.RLIMIT_FSIZE, (1 << 20, 1 << 20))         # files of 1 MB at most

def run(code):
    r = subprocess.run([sys.executable, "-c", code], preexec_fn=limited, capture_output=True, text=True, timeout=10)
    last = r.stderr.strip().splitlines()[-1] if r.stderr.strip() else r.stdout.strip() or "(ended by a signal)"
    return f"exit {r.returncode:>3} | {last[:64]}"

print("harmless  ", run("print(sum(range(1000)))"))
print("endless   ", run("while True: pass"))
print("memory    ", run("x = 'a' * (900 << 20)"))
print("disk      ", run("f = open('big', 'wb')\nwhile True: f.write(b'x' * 100_000); f.flush()"))
```

An exit number below zero means: ended by a signal. The kernel has simply switched the program off.

This works on Linux. macOS knows the same function, but does not enforce every limit.

## Limits for a whole group

The gap: each limit holds **per process**. Ten processes may use ten times 300 MB. For the whole group, there are **cgroups** ("control groups"). You create a group, write limits into files, and put the process in. All its children stay inside.

```sh plain
# as administrator, on a system with cgroup v2 (the standard today). Not run here.
mkdir /sys/fs/cgroup/agent
echo 512M        > /sys/fs/cgroup/agent/memory.max
echo 64          > /sys/fs/cgroup/agent/pids.max
echo "50000 100000" > /sys/fs/cgroup/agent/cpu.max      # 50 of 100 milliseconds: half a processor
echo $$          > /sys/fs/cgroup/agent/cgroup.procs
```

The names of the files come from the documentation of the kernel. Without an entry, there is **no limit**. ([cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html)) [[documented]] With containers, you write the same thing like this:

```sh plain
docker run --memory 512m --pids-limit 64 --cpus 0.5 --network none IMAGE
```

```sketch w=600 h=180 alt="A group with a common limit of 512 megabytes and 64 processes. Four processes share it. A fifth that wants too much is ended."
box(20,24,420,130,'',{c:'ref',sw:3}); text(32,46,'group: together 512 MB, 64 processes, half a CPU',{size:15.5,c:'ref'}); [120,80,150,60].reduce((x,w,i)=>{box(x,66,w*.62,50,String(w),{c:'heap',fill:'heap',tc:'ink',size:17}); return x+w*.62+10},36); text(36,142,'410 MB used',{size:15.5,c:'soft'}); box(470,66,100,50,'+200',{c:'mut',fill:'mut',tc:'ink',size:18}); arrow([466,91],[332,91],{c:'mut'}); text(520,142,'ended',{size:17,c:'mut',anchor:'middle'})
```

## Time and output

Two limits are forgotten again and again:

- **Real time**, not computing time. `sleep 100000` uses no processor at all. Your harness needs a clock from outside.
- **Output.** A program that prints 5 GB of text fills up the memory of **your** harness, which politely reads along. Cut off after 20,000 characters.

Both are in the project [box.py](@project-box).

::: predict You kill the process after 10 seconds. The program had started three children. What happens to them?
---
They go on living, without parents. Your sandbox is gone, the children are calculating. So always end the **whole group** (`os.killpg`), or better: let everything run in its own PID namespace. If number 1 ends there, the kernel ends all the others.
:::

::: exercise Reasonable values
An agent runs tests of an average web project. Suggest: memory, processes, processors, real time, output, disk.
---
A point to start from: 4 GB, 256 processes, 2 processors, 10 minutes, 1 MB of output (of which 2,000 characters go to the model), 5 GB of disk. Then measure for a week: what do honest runs need at the 99th percentile? Twice that. Too tight limits produce mysterious errors, and the agent begins to "repair" a program that is fine. So the **message** must say which limit was reached.
:::

::: quiz Which attack is **not** stopped by a limit on computing time?
- [ ] An endless loop
- [x] `sleep` for a week while holding a place
- [ ] Mining cryptocurrency
---
For that, you need the clock on the wall.
:::

::: recap
- Processor, memory, processes, disk, plus real time and output.
- `setrlimit` per process, cgroups for the group.
- Without an entry, there is no limit.
- Always end the whole group, and say which limit it was.
:::
