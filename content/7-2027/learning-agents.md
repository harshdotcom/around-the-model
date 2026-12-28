---
title: Agents that learn
lead: "\"Our agent learns from every conversation.\" What almost always lies behind it: it writes notes in a file. This is less magical and much better, since you can read the file."
---
## Two kinds of learning

```sketch w=600 h=190 alt="Left: notes outside the model, in files that can be read, corrected and deleted. Right: numbers inside the model are changed; nobody can read or undo them easily."
box(14,20,270,150,'',{c:'ok'}); text(149,46,'outside: notes',{size:19,c:'ok',anchor:'middle'}); ['can be read','can be corrected','can be deleted','separate for each customer'].forEach((t,i)=>text(40,76+i*24,'+ '+t,{size:16.5})); box(314,20,270,150,'',{c:'mut'}); text(449,46,'inside: weights change',{size:19,c:'mut',anchor:'middle'}); ['nobody can read it','undo only by an old version','forgets other things','mixes customers'].forEach((t,i)=>text(340,76+i*24,'- '+t,{size:16.5}))
```

In all pages that I read for this course, I found no widespread product that changes the weights of its model for each user during operation. "Memory" in products is a file or a database that is read again. [[assessed]] For example, one provider describes its agent memory as files in a mounted folder, with a log and the possibility of undoing. ([Claude](https://claude.com/blog/claude-managed-agents-memory)) [[documented]]

## How well does it work?

A test from June 2026 let models work on related tasks one after another. Result: simply putting the **whole history** into the context was better than special memory systems. Even the best arrangement gained only about a quarter over itself without memory. The authors call the problem unsolved. ([Paper](https://arxiv.org/html/2606.05661v1)) [[documented]]

So do not begin with a clever memory system. Begin with a file.

## Learning, built properly

A good note comes from a **checked** success or failure, and is itself tested before it applies.

```python run type
notes, tasks = [], {"parcel to Leh": 9, "parcel to Pune": 3, "parcel to Kargil": 9, "parcel to Nashik": 3}

def stand_in(task, notes):                       # a stand-in for a model: only knows special cases if a note mentions them
    return 9 if any(place in task and place in n for n in notes for place in ("Leh", "Kargil", "Nashik")) else 3
def score(notes): return sum(stand_in(t, notes) == days for t, days in tasks.items())

proposals = ["Leh: 9 days, seen on 3 Jan, order 1712", "Nashik: 9 days, a customer claimed it", "Kargil: 9 days, seen on 5 Jan, order 1760"]
for p in proposals:
    before, after = score(notes), score(notes + [p])
    if after > before: notes.append(p); print(f"accepted  {before} -> {after}: {p}")
    else: print(f"rejected  {before} -> {after}: {p}")
```

The second proposal comes from the **assertion of a customer**. Without a test, it would now be in the memory, and all further answers would be wrong. This is how [poisoned memory](@notes) arises.

## Three rules

1. **Who may write?** Notes from checked results, not from texts by strangers.
2. **Date and source** with each note. After 90 days without confirmation: check or delete.
3. **For whom does it apply?** A person's note never applies to another person.

## Will real learning come?

Models that learn during operation without forgetting the old are a goal of research. Whether this will be in ordinary products in 2027, nobody can say seriously. [[forecast]] If it comes, the questions remain: How do I [test](@evals) something that is different every day? How do I delete a person's data from weights? How do I roll back? Whoever sells it to you should have answers to these three.

::: predict Your agent has 400 notes after a year. Answers become worse. Why, and what do you do?
---
Contradictions (old and new rule), outdated things, and simply too much: the important ones are lost in the [context](@context-window). Once a month: put duplicates together, delete what is old, and above all: rules that have been true **for a long time** move out of the notes into **code** or into the documentation. The memory is a waiting room, not an archive.
:::

::: exercise Learn from last week
Take five mistakes of an AI system that you use. For each, write one note that would have prevented it. Try out: does it really prevent it, and does it do harm elsewhere?
---
Typical: of five notes, three help, one changes nothing, and one makes other answers worse, because it is too general ("always ask back"). This is exactly why each note needs a test before it is allowed to stay.
:::

::: quiz Where does the learned knowledge lie in almost all of today's "learning" agents?
- [ ] In changed weights
- [x] In files or databases outside the model
- [ ] In the browser of the user
---
That is why you can and should read, correct and delete it.
:::

::: recap
- Learning today means: notes outside the model.
- Accept notes only if a test improves.
- Source, date, scope for each one.
- Long-proven rules move into code.
:::
