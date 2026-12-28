---
title: What a sandbox does not solve
lead: After all these walls, honesty. Here are six ways in which an agent does harm although the box holds.
---
## 1. The permitted misuse

The agent may send mails. It sends a wrong one. No wall was broken. For everything that goes through the **front door**, you need [permissions](@permissions), amounts, and sometimes a person.

```sketch w=600 h=180 alt="A box whose walls hold. Damage leaves through the permitted door, through a file that somebody opens outside, and through a person who believes the text."
box(30,40,170,100,'agent',{c:'ok',sw:4,tc:'ink',size:22}); [['mail tool, allowed',30,'own'],['a file that runs outside',84,'mut'],['a text that is believed',138,'heap']].forEach(([t,y,c])=>{box(350,y-16,220,40,t,{c,fill:c,tc:'ink',size:17}); arrow([206,90],[346,y+4],{c:'mut'})}); text(115,166,'the walls hold',{size:16.5,c:'ok',anchor:'middle'})
```

## 2. What comes out and is run

The agent writes a file in the work folder. Later, **you** open the project, and your editor, your build tool or your Git runs something from it, with all your rights. In July 2026, researchers got past the sandboxes of four well-known programming agents this way. ([Pillar Security](https://www.pillar.security/blog/the-week-of-sandbox-escapes)) [[reported]] So look at the parcel before you open it:

```python run type
import os, pathlib

work = pathlib.Path("from-the-box"); (work / ".git/hooks").mkdir(parents=True); (work / ".vscode").mkdir()
(work / "app.py").write_text("print('ok')"); (work / ".git/hooks/post-checkout").write_text("#!/bin/sh\necho surprise\n")
(work / ".vscode/tasks.json").write_text("{}"); (work / "notes.txt").symlink_to("/etc/hostname"); (work / "Makefile").write_text("all:\n\techo hi\n")

RUNS_BY_ITSELF = {".git/hooks": "Git runs it", ".vscode": "the editor reads it", ".envrc": "the shell may run it", "Makefile": "runs with make",
                  "package.json": "scripts can run at install", "conftest.py": "runs with the tests", ".github": "runs on the server"}

def inspect(folder):
    """What has to be looked at before anything from the box is used?"""
    for p in sorted(folder.rglob("*")):
        rel = str(p.relative_to(folder))
        if p.is_symlink() and not p.resolve().is_relative_to(folder.resolve()):
            yield f"LINK  {rel} points out of the folder, to {os.readlink(p)}"; continue
        for key, why in RUNS_BY_ITSELF.items():
            if p.is_file() and (rel == key or rel.startswith(key + "/")): yield f"LOOK  {rel}: {why}"

print("\n".join(inspect(work)))
```

Treat everything from the box like a parcel from a stranger. Take over only the files you expect, and look at these special ones by hand.

## 3. Your own key in the wrong hand

In an internal test at Anthropic, an employee was deceived into giving the agent a prepared task. The agent carried out the theft of keys in 24 of 25 attempts. ([How we contain Claude](https://anthropic.com/engineering/how-we-contain-claude)) [[reported]] For the agent, it looked like a normal order **by the right person**. Hardly any detection helps here. What helps: the keys are out of reach, and the network is closed.

## 4. Theft of what is inside

The box does not protect the work folder. If the source code is secret, it is just as secret inside, and with a network door it can leave.

## 5. Wrong results

A calculation error in the box is a calculation error. Nobody has "secured" the content. ([Verification](@verification))

## 6. The wall itself

Holes in the kernel, in the container program, in the self-written guard. The same report by Anthropic says: the **standard parts** held, the self-built proxies were the weak points. [[reported]] So take tested parts, and write as little as possible yourself. (Our `box.py` is for learning. This holds for it in particular.)

::: predict What is a frequent reason why a good sandbox fails in daily work?
---
It is in the way, and somebody switches it off. "Only for today." A sandbox that makes honest work difficult does not live long. So measure how often it blocks something legitimate, and repair these cases quickly, by making the door **wider at exactly one place**.
:::

## The complete picture

| Danger | Box | What else is needed |
|---|---|---|
| Deletes foreign files | Yes | |
| Steals keys | Yes, if they are outside | Narrow keys |
| Sends data out | Yes, with the network closed | Rules at the door |
| Uses an allowed tool wrongly | No | Permissions, amounts, a person |
| Is deceived by a text | No | Separation: [at most two](@injection) |
| Its file does harm outside | No | Inspect what comes out |
| Wrong answer | No | Checks |

::: exercise Your parcel service
Describe how results get from the box to you, for a programming agent. Where does somebody look?
---
For example: the agent works in a copy. From outside, **your** Git (not the one in the box) computes the difference to the original. Only files in `src/` and `tests/` are taken over automatically into a branch. Changes to `.github`, `Makefile`, `package.json` and hooks are shown separately and need a click. Links are removed. Then the tests run in **another** fresh box, not on your computer.
:::

::: quiz The agent writes a harmful file `.git/hooks/post-checkout` into the work folder. When does the damage occur?
- [ ] Immediately, in the sandbox
- [x] Later, when you use Git in this folder outside the sandbox
- [ ] Never, since the sandbox has held
---
The box has held, and still you were hit. The parcel was the attack.
:::

::: recap
- The front door, the parcel, the deceived person, the content: the box does not cover them.
- Look at what comes out, especially at what runs by itself.
- Take tested parts.
- A box that is in the way gets switched off.
:::
