---
title: When several share the work
lead: Two agents take the same task. Or both change the same file. Every kitchen has rules for this, and so does every database.
---
## Three ways it goes wrong

1. **Double work**: two take the same task.
2. **Overwriting**: B saves its old version over the new one of A.
3. **Orphans**: C took a task and died. Everyone thinks C is on it.

All three have been solved for 50 years. The tools: claiming, versions, and time limits.

## Claiming a task, with an expiry date

```python run type vary
import sqlite3, threading, time

db = sqlite3.connect("work.db", check_same_thread=False, isolation_level=None)
db.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, name TEXT, owner TEXT, until REAL, done INTEGER DEFAULT 0)")
db.executemany("INSERT INTO tasks (name) VALUES (?)", [(f"supplier {i}",) for i in range(1, 9)])
lock, log = threading.Lock(), []

def claim(owner, seconds=0.5):
    """Find and mark in ONE operation. Expired claims are free again."""
    with lock:
        row = db.execute("""UPDATE tasks SET owner = ?, until = ? WHERE id =
            (SELECT id FROM tasks WHERE done = 0 AND (until IS NULL OR until < ?) ORDER BY id LIMIT 1)
            RETURNING id, name""", (owner, time.time() + seconds, time.time())).fetchone()
    return row

def finish(task, owner):
    with lock:
        return db.execute("UPDATE tasks SET done = 1 WHERE id = ? AND owner = ?", (task, owner)).rowcount == 1

def worker(owner, dies_at=None):
    count = 0
    while time.time() < end:
        task = claim(owner)
        if not task: time.sleep(0.05); continue
        count += 1
        if count == dies_at: log.append(f"{owner} died with {task[1]}"); return
        time.sleep(0.02)
        if finish(task[0], owner): log.append((task[1], owner))

end = time.time() + 1.5
team = [threading.Thread(target=worker, args=a) for a in [("A",), ("B",), ("C", 2)]]
[t.start() for t in team]; [t.join() for t in team]
done = [l for l in log if isinstance(l, tuple)]
print([l for l in log if isinstance(l, str)])
print(len(done), "tasks done,", len({n for n, _ in done}), "different ones")
```

C has died, and its task was nevertheless done, by A or B, after the claim had run out. Nobody needed to know that C was dead.

```sketch w=600 h=172 alt="A task goes from free to claimed until a time, and then to done. If the time runs out, it is free again."
box(20,50,110,50,'free',{c:'soft',tc:'ink'}); box(230,50,150,50,'claimed by C\nuntil 10:05',{c:'own',fill:'own',tc:'ink',size:17}); box(480,50,100,50,'done',{c:'ok',fill:'ok',tc:'ink'}); arrow([134,66],[226,66]); arrow([384,75],[476,75],{c:'ok'}); arrow([300,104],[80,104],{bend:-.35,c:'mut'}); text(190,166,'10:05 is over',{size:17,c:'mut',anchor:'middle'})
```

## Changing something together

For a common result, there are three tested ways:

| Way | How | When |
|---|---|---|
| **One writes** | Others hand in proposals | The usual case |
| **Own copy** | Everybody works on their own copy, at the end they are joined | Programming: Git branches or worktrees |
| **Version check** | "Save, if the version is still 7" | Records in a database |

```python run type
doc = {"version": 7, "text": "Price: 100"}

def save(text, based_on):
    if doc["version"] != based_on:
        return f"refused: now version {doc['version']} with '{doc['text']}'. Read again and repeat."
    doc.update(version=based_on + 1, text=text)
    return f"saved as version {doc['version']}"

a = b = doc["version"]                      # both read version 7
print("A:", save("Price: 120", a))
print("B:", save("Price: 100, delivery free", b))
```

B's error text again contains everything that is needed to do it right the second time.

::: case Sixteen agents, one compiler
In February 2026, Anthropic let 16 agents write a C compiler in Rust: about 2,000 sessions in two weeks for just under 20,000 dollars. They divided the work with simple **lock files**: whoever creates the file `parse_if.txt` has the task. ([Report](https://www.anthropic.com/research/building-c-compiler)) [[reported]] The second lesson of the report is more important: it worked because there was a nearly perfect **test**, namely another compiler that already gives the right answers.
:::

::: predict Why does the claim last half a second in the example and not an hour?
---
If C dies, its task lies there for that long. Too short is bad as well: if the work takes longer, another one takes it away, and both do it. The usual solution: short claims that are **renewed** as long as somebody is alive. Then a dead one is recognised quickly, and a slow one is left in peace.
:::

::: exercise And if both have finished?
A was slow, its claim ran out, B took over. Now both report "done". What does the code do?
---
`finish` only sets it if the owner is still right. A's report changes 0 rows and is discarded. But if the work had an effect **outside** (a mail was sent), it has now happened twice. This is why effects need their own protection: [exactly once](@durable).
:::

::: quiz Which rule prevents most conflicts?
- [x] One writes, the others propose
- [ ] Everyone tells everyone what they are doing
- [ ] Larger models
---
What is written by one cannot be overwritten by another.
:::

::: recap
- Claim in one operation, with an expiry date.
- Report "done" only if the claim is still valid.
- One writes, or own copies, or a version check.
- A good test makes teams possible in the first place.
:::
