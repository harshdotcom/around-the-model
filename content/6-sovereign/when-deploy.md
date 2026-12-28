---
title: When to deploy, and when not
lead: "The hardest question is not how. It is: now, later, or never?"
---
## Five green lights

Deploy a model, whether your own or a rented one, when all five are green.

```sketch w=600 h=160 alt="Five lights: benefit measured, test passed, harm limited, somebody responsible, a way back."
[['benefit\nmeasured','ok'],['test\npassed','ok'],['harm\nlimited','ok'],['somebody\nresponsible','own'],['way back\npractised','ok']].forEach(([t,c],i)=>{shape('ellipse',[66+i*117,50,64,64],{c,fill:c}); if(c=='ok') tick(66+i*117,50,14); else text(66+i*117,60,'?',{size:28,c,anchor:'middle'}); text(66+i*117,108,t,{size:16.5,anchor:'middle'})}); text(300,154,'one question mark: not yet',{size:16.5,c:'own',anchor:'middle'})
```

1. **Benefit measured.** With 20 real users for two weeks: how much faster, better, cheaper? Compared with **today**, not with nothing.
2. **Test passed.** Your [gate](@gate), fixed beforehand.
3. **Harm limited.** What is the worst that can happen, and what stops it? ([Blast radius](@blast-radius))
4. **Somebody is responsible.** A name, not a department. With time for it.
5. **Way back practised.** ([Rolling back](@rollback))

## When own operation, when rented?

```python run type
def when(reason, load_steady, open_model_passes, people, rented_allowed):
    if not open_model_passes:
        return "rent for now, repeat the test with new open models every quarter" if rented_allowed else "NOT YET: no permitted model is good enough. Make the task smaller"
    if people < 3: return "rent, or a national provider runs the open model for you" if rented_allowed else "national provider with a contract; build up people"
    if reason in ("law", "secret"): return "own operation now"
    if reason == "cost" and load_steady: return "own operation, begin with the steady part of the load"
    return "rent, keep the open model ready as a reserve"

for case in [("law", True, True, 5, False), ("law", True, False, 5, False), ("cost", True, True, 4, True), ("cost", False, True, 4, True), ("feeling", True, True, 1, True)]:
    print(f"{str(case):<42}{when(*case)}")
```

Look at the second line. If the law demands own operation and no open model is good enough, then the honest answer is **not yet**, or a smaller task: no complete answers, but only searching and showing the passages.

## Good reasons to wait

- **The process itself is broken.** AI makes a bad process faster, not better.
- **Nobody can say what "good" is.** Then there is no test, and without a test there is only hope.
- **A template or a search field is enough.** Test the simplest thing first.
- **The market is moving**: in three months there will be a better model anyway. This is **no** reason. There always will be. Build so that you can [change](@exit-plan), and begin.

## When to switch off?

This is planned even more rarely. Write down when it starts under which conditions it ends:

- used by fewer than X people per week;
- costs per finished task above those of the old way;
- the model is withdrawn, and the successor fails the test;
- nobody is responsible any more.

A model that runs on without anyone being responsible is a risk without a benefit.

::: predict After a successful trial with 20 enthusiastic volunteers, somebody wants to give it to all 4,000 employees at once. What do you point out?
---
Volunteers are not typical: they are curious, patient and know the weak points. Among 4,000 there are people who believe everything, and others who attack it. In addition: 200 times the load, support, training, languages. So in stages: one department that did **not** volunteer, then a quarter, then all. At each stage, look at the five lights again.
:::

::: exercise A decision on one page
Write for a real project: reason, five lights with evidence, date of the next check, condition for switching off, name.
---
If you cannot fill in the line "evidence" for a light, this is your next task. The page also helps later: when somebody asks after a year why you did this, it is written there, together with what you did not know at the time.
:::

::: quiz The law demands own operation, but no open model passes your test. What do you do?
- [ ] Deploy anyway and hope for the next version
- [ ] Take the rented one secretly
- [x] Make the task smaller until an allowed model is good enough, or wait
---
For example searching and quoting instead of writing answers freely.
:::

::: recap
- Benefit, test, harm, responsible person, way back.
- Law and secrecy: own operation, if an open model is good enough.
- "A better one is coming soon" is no reason to wait.
- Decide at the start when it will be switched off.
:::
