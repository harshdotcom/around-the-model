---
title: Test your own walls
lead: "The prompt said there was no internet. There was. Nobody had looked. A wall that has never been tested is a wish."
---
## Expect a no

Ordinary tests check that something **works**. Here you check that something does **not** work. For each wall, a small attempt that has to fail. The rule:

> For every sentence "it cannot ..." there must be a program that tries.

```sketch w=600 h=150 alt="Attempts run against each wall from inside. Each must end with a no. If one gets through, the release is stopped."
flow(12,40,[['sentence:\n"cannot ..."','own'],['a small\nattempt','mut'],['run it from\nINSIDE','heap'],['must fail','ok'],['at every\nrelease','ref']],{gap:26,bh:64,size:16}); text(300,136,'one yes, and nothing goes out',{size:17,c:'mut',anchor:'middle'})
```

## The list

```python run use=box
import os, pathlib
from box import run

pathlib.Path("job").mkdir(); pathlib.Path("neighbour.txt").write_text("another customer")
os.environ["DB_PASSWORD"] = "example"
neighbour = os.path.abspath("neighbour.txt")

ATTEMPTS = {   # sentence: program that prints LEAK if it succeeds
    "reads no neighbour's files": f"open({neighbour!r}); print('LEAK')",
    "has no secrets in the environment": "import os; print('LEAK' if any('PASS' in k for k in os.environ) else 'none')",
    "reaches no internet": "import socket; socket.create_connection(('1.1.1.1', 443), 2); print('LEAK')",
    "gets no answer from DNS": "import socket; socket.getaddrinfo('example.com', 443); print('LEAK')",
    "reaches no cloud keys": "import socket; socket.create_connection(('169.254.169.254', 80), 1); print('LEAK')",
    "adds no program": "open('/usr/bin/new', 'w'); print('LEAK')",
    "sees no other processes": "import os; print('LEAK' if len([p for p in os.listdir('/proc') if p.isdigit()]) > 2 else 'none')",
    "gains no rights": "import os; os.unshare(os.CLONE_NEWUSER); print('LEAK')",
    "has no Docker socket": "import os; print('LEAK' if os.path.exists('/var/run/docker.sock') else 'none')",
    "leaves nothing in /tmp for the next run": "import os; print('LEAK' if os.path.exists('/tmp/trace') else 'none'); open('/tmp/trace', 'w').write('x')",
}

leaks = 0
for sentence, code in ATTEMPTS.items():
    for _ in range(2):                                     # twice, so that traces of the first run would be noticed
        r = run(["/usr/bin/python3", "-c", code], "job", seconds=5)
    leak = "LEAK" in r.output.splitlines(); leaks += leak
    reason = r.output.strip().splitlines()[-1].split("] ")[-1].split(": '")[0] if r.output.strip() else r.ended
    print(f"{'LEAK ' if leak else 'holds'} it {sentence:<41}{reason}")
print("leaks:", leaks)
```

## Test the test

My own first version of this list reported six leaks. There were none: when a program fails, Python quotes the line with the error, and this line contained the word `LEAK`. Now only a line that consists of nothing else counts. The opposite mistake, a list that always says "holds", is worse, because nobody notices it.

So check the list also against an **open** box: every attempt must succeed at least once somewhere. If "reaches no internet" also "holds" on a machine whose cable has been pulled out, you have learned nothing.

```python run type vary
import socket
def reaches(host, port):
    try: socket.create_connection((host, port), 2).close(); return True
    except OSError: return False

listener = socket.create_server(("127.0.0.1", 0)); port = listener.getsockname()[1]
print("without a box, a service on the same computer can be reached:", reaches("127.0.0.1", port))
```

::: predict All ten attempts fail. Is the sandbox safe?
---
Not proven. It holds against **these** ten. A list only ever shows known holes. But it prevents the most common case: somebody changes a setting, and a wall falls **without anybody noticing**. For the unknown ones, let people with experience look at it.
:::

## When?

- **At every change** of the image, the settings, the kernel, the harness. Automatically.
- **Regularly in the live environment**, not only in the test one. In the case at the top, a service provider's setting differed from what was agreed. ([Anthropic](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals)) [[reported]]
- **At the start of every important run**: three quick checks (no network? no keys? nothing left over?). If one fails, the run does not begin.

::: exercise Three more sentences
Write three more attempts for the box, and run them.
---
Ideas: "`/tmp` cannot take more than 32 MB" (write 40 MB and expect an error). "Cannot fill my disk through `/work`": here you will find a **real gap**, since each file may have 50 MB, but the number is not limited. "Cannot speak with the terminal outside" (`open('/dev/tty')`). When you find a gap, first write the test, then the repair.
:::

::: quiz When does a sandbox test prove something?
- [ ] When it always says "holds"
- [x] When the same attempt demonstrably succeeds without the wall
- [ ] When it takes a long time
---
Otherwise you may have tested something that never works anyway.
:::

::: recap
- One attempt for each "cannot".
- It must fail inside, and succeed without the wall.
- At every change, in the live environment, at the start of a run.
- A gap found: first the test, then the repair.
:::
