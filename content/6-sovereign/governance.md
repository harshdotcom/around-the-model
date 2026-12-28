---
title: Governance without paper mountains
lead: Governance sounds like files. In truth, it is five questions that somebody can answer at any time. If the answers fit on one page, it works.
---
## Five questions

1. **What do we have?** A list of all AI systems.
2. **Who is responsible?** A person per system.
3. **What may it do?** Data, purpose, rights, limits.
4. **How do we know that it is good?** Test, date, result.
5. **What happens if it goes wrong?** Stop, report, repair.

```sketch w=600 h=150 alt="A small register card per system with five fields, and a loop: at every change it is looked at again."
box(20,16,250,120,'',{c:'own'}); ['what: letter assistant v4','who: Meera Nair','may: name, address; drafts','good: 47 of 50, 12 Dec','wrong: stop button, 6 h, 72 h'].forEach((t,i)=>text(32,38+i*22,t,{size:15})); arrow([276,76],[336,76]); box(340,46,230,60,'every change:\nlook at the card again',{c:'ref',tc:'ink',size:17}); text(455,132,'and each quarter',{size:16,c:'soft',anchor:'middle'})
```

## The register as a file in the repository

Not in a spreadsheet that nobody opens. As a file beside the code, which is **checked** automatically: no card, no release.

```python run type
import datetime as dt, json
cards = json.loads("""[
 {"name": "letter assistant", "owner": "Meera", "data": ["name", "address"], "acts": "draft", "tested": "2026-12-12", "score": 0.94, "stop": "flag LETTERS_OFF"},
 {"name": "refund agent", "owner": "", "data": ["orders", "payments"], "acts": "alone", "tested": "2026-05-02", "score": 0.91, "stop": ""},
 {"name": "menu translator", "owner": "Ravi", "data": [], "acts": "draft", "tested": "2026-03-01", "score": 0.88, "stop": "switch off"}]""")

def problems(card, today=dt.date(2026, 12, 28)):
    risk = (card["acts"] == "alone") * 2 + bool({"payments", "health", "name"} & set(card["data"]))
    age = (today - dt.date.fromisoformat(card["tested"])).days
    if not card["owner"]: yield "nobody is responsible"
    if not card["stop"]: yield "no stop button"
    if age > {0: 365, 1: 180}.get(risk, 90): yield f"last test {age} days ago, too old for risk {risk}"
for c in cards:
    p = list(problems(c)); print(f"{'ok    ' if not p else 'STOP  '}{c['name']:<18}{'; '.join(p)}")
```

The limits rise with the risk. The menu translator may be tested once a year. Whatever acts **alone** needs a check each quarter.

## Who decides?

Three levels, no more:

| Risk | Example | Who decides |
|---|---|---|
| Low | Internal drafts, public data | The team itself |
| Medium | Personal data, or customers see it | Team plus one person from data protection or security, within a week |
| High | Decides about people or money, or acts alone | A small group with a real right to say **no** |

"Within a week" is important. If the official way takes three months, people take the unofficial one. Then you have AI without governance, which is worse than none.

## Frameworks for looking things up

You do not have to invent the list. The Reserve Bank's [guidance](@india-rules) of December 2026, Singapore's framework for agents ([IMDA](https://www.imda.gov.sg/-/media/imda/files/about/emerging-tech-and-research/artificial-intelligence/mgf-for-agentic-ai.pdf)) and the duties of the [EU law](@eu-rules) agree in the core: limit beforehand, name responsible people, technical limits rather than instructions to the model, inform users. [[documented]]

::: predict A company has a 60-page AI guideline and no register. Another has a register with 12 cards and half a page of rules. Which is better prepared for a visit by the authority?
---
The second. The first question of every auditor is: "Which systems do you have?" And the second: "Show me one, with test and log." Sixty pages about principles do not answer either.
:::

::: exercise Write one card
For an AI use in your surroundings, perhaps your own at work. Five fields. Which one is hardest?
---
Usually "how do we know that it is good?" Many uses have never been tested, only liked. A test with 20 examples takes an afternoon, and then the card is true.
:::

::: quiz What is the most important property of a good register?
- [ ] That it is complete in every detail
- [x] That it is checked automatically with every release, and so cannot become out of date
- [ ] That it looks nice
---
What is not looked at automatically is wrong after three months.
:::

::: recap
- What, who, may, good, wrong: five fields per system.
- The register lies beside the code and is checked.
- More risk: more frequent tests and a real "no".
- A quick official way prevents secret ways.
:::
