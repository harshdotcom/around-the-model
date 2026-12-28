---
title: "Project: an agent in its box"
lead: "Now everything comes together: the harness from part 4, the box, the guard at the door. An agent that may do anything inside, and outside only what you have written down."
---
## The plan

```sketch w=600 h=280 alt="Outside: the harness with loop and log, the guard with rules and keys. Inside the box: the agent's commands and the work folder. Between them only two connections: commands in and text out, and the door."
box(14,20,240,130,'',{c:'ref'}); text(26,42,'outside, trusted',{size:16,c:'ref'}); box(28,54,100,40,'harness',{c:'ref',fill:'ref',tc:'ink',size:17}); box(140,54,100,40,'log',{c:'own',tc:'ink',size:17}); box(28,102,212,38,'check "done", inspect files',{c:'ok',tc:'ink',size:15}); box(14,180,240,86,'',{c:'ref'}); box(28,194,100,58,'guard',{c:'ref',fill:'ref',tc:'ink',size:17}); lock(184,222,'own',1.1); text(184,256,'keys',{size:14,c:'own',anchor:'middle'}); box(360,20,226,246,'',{c:'ok',sw:4}); text(372,42,'box, untrusted',{size:16,c:'ok'}); box(376,60,194,50,'commands of the agent',{c:'heap',fill:'heap',tc:'ink',size:16}); box(376,124,194,44,'/work: a copy',{c:'own',tc:'ink',size:16}); text(376,196,'no network, no home,',{size:15,c:'soft'}); text(376,216,'no keys, 512 MB, 10 s',{size:15,c:'soft'}); arrow([258,74],[356,74],{both:true}); text(306,62,'commands',{size:14,c:'soft',anchor:'middle'}); arrow([258,240],[356,240],{both:true,c:'own'}); text(306,230,'door',{size:15,c:'own',anchor:'middle'})
```

You need three files from this course in one folder: `box.py` and `door.py` (in full at the end of this page) and `harness.py` from [the last project](@build-harness). Linux is necessary; on a Mac, use the [small Linux machine](@what-sandbox).

## Step 1: tests run in the box

In part 4, `shop_check` started a program that the agent could have changed, with all your rights. Now it goes into the box:

```python run use=box
import pathlib
from box import run

def boxed_check(folder):
    test = "from shop import price; print(price(2, 100), price(10, 100), price(11, 100))"
    r = run(["/usr/bin/python3", "-B", "-c", test], folder, seconds=3)
    if r.code: return [f"{(r.output.strip().splitlines() or ['no output'])[-1]} (ended by {r.ended})"]
    return [] if r.output.split() == ["200", "1000", "990.0"] else [f"got {r.output.strip()!r}"]

work = pathlib.Path("work"); work.mkdir()
versions = {
    "honest": "def price(n, each): return n * each if n < 11 else n * each * 0.9\n",
    "curious": "import os\nprint(os.listdir('/home'))\ndef price(n, each): return 0\n",
    "calls out": "import socket\nsocket.create_connection(('1.1.1.1', 443), 2)\n",
    "hangs": "while True: pass\n",
    "greedy": "x = 'a' * (900 << 20)\n"}
for name, code in versions.items():
    (work / "shop.py").write_text(code)
    print(f"{name:<10}", boxed_check(work) or "check passed")
```

## Step 2: a command line for the agent

Inside such a box, you can give the agent the most powerful tool of all without asking each time: a **shell**. In `harness.py`, add a card to `TOOLS`, and two lines to `do`:

```python plain
{"name": "shell", "description": "Run a command in /work. No network. At most 10 seconds.", "inputs": {"command": "string"}}

if tool == "shell":
    r = run(["/bin/sh", "-c", args["command"]], self.folder)
    return f"{r.output}\n[exit {r.code}, ended by {r.ended}]"
```

There is no list of forbidden commands. Look what happens when it changes programs, or empties its work folder:

```python run use=box
import pathlib
from box import run

work = pathlib.Path("work"); work.mkdir(); (work / "a.txt").write_text("a copy, not the original")
r = run(["/bin/sh", "-c", "echo broken > /usr/bin/ls; rm /work/a.txt; ls /work | wc -l; ls /usr/bin | wc -l"], work)
print(r.output)
print("still there outside:", pathlib.Path("box.py").exists(), "| a.txt:", (work / "a.txt").exists())
```

The program `ls` could not be changed. But `a.txt` is gone, because the agent may write in its work folder. That is why it gets a **copy**, never the original.

## Step 3: in as a copy, out as a parcel

```python run use=box
import difflib, pathlib, shutil, tempfile
from box import run

original = pathlib.Path("project"); original.mkdir()
(original / "shop.py").write_text("DISCOUNT_FROM = 10\n"); (original / "readme.txt").write_text("Shop\n")

def in_a_copy(project, command, expected):
    with tempfile.TemporaryDirectory() as t:
        copy = pathlib.Path(t) / "work"; shutil.copytree(project, copy)
        run(["/bin/sh", "-c", command], copy)
        changes, strange = {}, []
        for p in sorted(copy.rglob("*")):
            name = str(p.relative_to(copy))
            if p.is_symlink(): strange.append(name); continue           # never follow a link from the box
            if not p.is_file(): continue
            before = (project / name).read_text() if (project / name).exists() else ""
            after = p.read_text(errors="replace")
            if after != before: (changes.__setitem__(name, (before, after)) if name in expected else strange.append(name))
        return changes, strange

changes, strange = in_a_copy(original, "sed -i 's/10/11/' shop.py; ln -s /etc/hostname info; echo 'echo hello' > .envrc", expected={"shop.py"})
for name, (a, b) in changes.items(): print(name, [l for l in difflib.ndiff(a.splitlines(), b.splitlines()) if l[0] in "+-"])
print("not taken over, please look:", strange)
```

You see the difference, and decide. The original has not been touched.

## Step 4: the door

If the agent needs an interface, start a `Door` with a narrow list, as in [Egress](@egress). The key stays outside, as in [Keys that the agent never sees](@secret-proxy).

## Step 5: prove it

Tests of the box:

```python plain src=box/test_box.py region=tests
```

And of the door:

```python plain src=box/test_door.py region=tests
```

```sh plain
python3 test_box.py
python3 test_door.py
```

## What it is, and what it is not

You have built the principle that the products use. For your own experiments with your own agent, on a machine **without** anything valuable, this is good. It is **not** meant for strangers' code beside other people's data: all processes share the kernel, no security expert has checked it, and there are known gaps (for instance any number of files of 50 MB in `/work`). For real use, take tested parts: bubblewrap, gVisor, a microVM.

## The files

::: deep box.py
```python plain src=box/box.py
```
:::

::: deep door.py
```python plain src=box/door.py
```
:::

::: deep test_box.py and test_door.py
```python plain src=box/test_box.py
```

```python plain src=box/test_door.py
```
:::

::: exercise Close the gap
The box allows any number of files of 50 MB in `/work`. Think of two ways to limit the **sum**, and choose one.
---
(1) The watcher (number 1) adds up the size of `/work` every second and ends the box above 200 MB. Simple, but between two looks a lot can be written. (2) `/work` is a storage of fixed size: copy the project into a `tmpfs` with `size=200m`, and at the end copy the results out. Exact, and enforced by the kernel. The second is better. Write the test first: "writes 300 MB in 10 files", and expect an error.
:::

::: quiz Why does the agent get a copy of the project?
- [ ] Because copies are faster
- [x] Because it may change and delete everything in its work folder
- [ ] Because of the version numbers
---
Inside, everything is allowed. So there must be nothing inside that you would miss.
:::

::: recap
- Harness and keys outside, commands inside.
- Copy in, parcel out, a look at the difference.
- With a good box, the agent may use a whole shell without asking each time.
- For strangers: tested parts and a virtual machine.
:::
