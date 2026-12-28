---
title: "Pattern: write and judge"
lead: One writes, one criticises, the first improves. It works very well, under one condition that is often forgotten.
---
## The loop

```sketch w=600 h=190 alt="A writer sends a draft to a judge. The judge returns concrete defects. After at most three rounds, the best version is taken or a person is called."
box(30,60,140,60,'writer',{c:'heap',fill:'heap',tc:'ink'}); box(320,60,140,60,'judge',{c:'ok',fill:'ok',tc:'ink'}); arrow([174,76],[316,76],{label:'draft'}); arrow([316,108],[174,108],{c:'mut'}); text(245,136,'"line 3: no source"',{size:17,c:'mut',anchor:'middle'}); arrow([464,90],[520,90],{c:'ok'}); text(526,96,'good',{size:20,c:'ok'}); text(245,176,'at most 3 rounds, then the best one or a person',{size:17,c:'soft',anchor:'middle'})
```

**The condition:** the judge must be able to say clearly what "good" means. "Tests pass" is clear. "Every number has a source" is clear. "It should be more inspiring" is not, and then the loop goes round in circles or makes the text worse in each round.

```python run type toy
import re

facts = {"4,300": "report p. 2", "12%": "report p. 5"}

def judge(text):
    """Three checks that anyone can repeat. A model could add a fourth, for tone."""
    defects = []
    for number in re.findall(r"\d[\d,]*%?", re.sub(r"\[.*?\]", "", text)):
        if number not in facts: defects.append(f"number {number} is not in the source")
        elif f"{number} [{facts[number]}]" not in text: defects.append(f"number {number} has no source behind it")
    if len(text.split()) > 25: defects.append("longer than 25 words")
    return defects

def writer(text, defects):
    """A stand-in: repairs exactly ONE defect per round, as models often do."""
    d = defects[0]
    n = re.search(r"number (\S+)", d)
    if "no source" in d: return text.replace(n.group(1), f"{n.group(1)} [{facts[n.group(1)]}]", 1)
    if "not in the source" in d: return re.sub(rf"[^.]*{re.escape(n.group(1))}[^.]*\.", "", text).strip()
    return " ".join(text.split()[:25])

def improve(text, rounds=4):
    best = (len(judge(text)), text)
    for r in range(1, rounds + 1):
        defects = judge(text)
        print(f"round {r}: {len(defects)} defects", defects[:1])
        if not defects: return text
        text = writer(text, defects)
        best = min(best, (len(judge(text)), text))
    return f"NOT FINISHED, best version with {best[0]} defects: {best[1]}"

print(improve("We sold 4,300 books. That is 12% more. Customers love us, 98% of them."))
```

Notice `best`. A loop can also make things **worse**. Keep the best version, not the last one.

## The judge needs fresh eyes

If the same model in the same conversation judges what it has just written, it mostly finds it good. It has all its own reasons in front of it. So: a new call, which sees only the **task**, the **result** and the **list of criteria**. Cognition reports that a second agent with a clean context finds about two errors per proposed program change, more than half of them severe. ([Cognition](https://cognition.com/blog/multi-agents-working), April 2026) [[reported]]

::: predict The judge receives as its task: "Find at least three defects." What will happen with a perfect text?
---
It will find three defects. Models do what they are told. Then the writer "repairs" something that was right. Ask instead: "List defects against these criteria. If there are none, say `none`." And test the judge with perfect examples too. ([Judges](@judges))
:::

## When does it pay?

Two questions, according to Anthropic: do results become **clearly better** when a person gives feedback? And can a model give **this kind** of feedback? If yes to both, try it. ([Building effective agents](https://www.anthropic.com/research/building-effective-agents)) [[documented]]

| Fits | Does not fit |
|---|---|
| Code against tests | Questions with one right number |
| Translation with a word list | Pure matters of taste |
| Reports with sources | Anything needed in two seconds |
| Answers against a rulebook | When the first try is right in 97% |

::: exercise Write criteria
For product descriptions in a shop. Five criteria, each decidable with yes or no.
---
1. All facts are in the data sheet. 2. The size is stated in centimetres. 3. No comparison with other shops. 4. Between 40 and 80 words. 5. The first sentence says what the thing is. Three of them can be checked by ordinary code. Do that first, it is free and is never in a bad mood.
:::

::: quiz The loop has reached its limit and there are still defects. What now?
- [ ] Send the last version
- [x] Take the best version, name the open defects and give it to a person or a simpler path
- [ ] Double the limit
---
An honest "not finished, two points open" is a usable result.
:::

::: recap
- Write, judge, improve, with a limit.
- Only with clear criteria. Code before model.
- The judge sees task and result, not the story behind it.
- Keep the best version, not the last.
:::
