---
title: Why most projects still fail
lead: Agents are getting better, and yet only one in five AI uses succeeds. The reasons are almost never in the model. This is good news, since they can be fixed.
---
## The sober picture

- **13%** of heads of IT report significant value from AI. **One in five** uses succeeds. ([Gartner](https://www.gartner.com/en/newsroom/press-releases/2026-10-19-gartner-survey-finds-only-13-percent-of-cios-say-their-enterprise-has-realized-significant-or-transformational-value-from-ai), October 2026) [[documented]]
- **37%** of companies see any effect on their profit, no more than a year before. (McKinsey, August 2026) [[documented]]
- **31%** have rules for the way from trial to operation. Only **17%** have rules for **stopping**. (Gartner) [[documented]]
- Among people who build agents, the greatest obstacle is now **security**, at 33%, twice as many as before. ([LangChain](https://langchain.com/state-of-agent-engineering), a seller; participants chose themselves) [[reported]]

```sketch w=600 h=150 alt="A funnel: many ideas, fewer trials, few in operation, few with measured benefit. Between trial and operation is the largest gap."
[['ideas',210,'soft'],['trial',150,'ref'],['in use',70,'own'],['benefit\nmeasured',44,'ok']].forEach(([t,h,c],i)=>{const hh=h*.5; box(16+i*150,64-hh/2,112,hh,'',{c,fill:c=='soft'?undefined:c}); text(72+i*150,132,t.replace('\n',' '),{size:16.5,anchor:'middle'}); if(i<3) arrow([132+i*150,64],[162+i*150,64],{c:'soft'})}); cross(297,64,12,'mut')
```

## Seven reasons, and what helps

1. **Nobody measured how it was before.** Then nobody can prove a benefit. Measure for a week **before** the start.
2. **The demo was the project.** A demo shows the best case.
3. **The wrong task.** Impressive instead of frequent and boring.
4. **Time saved, but not used.** If everybody is five minutes faster and nothing changes, you see it in no balance sheet.
5. **No tests.** So every change is a danger, so nobody changes anything.
6. **Security was asked at the end**, and said no.
7. **Nobody dares to stop it.**

## Choose the task

```python run type
ideas = [   # per month: how often, minutes each, share that AI can take over; and: result checkable? damage if wrong 1 to 5
    ("write the annual strategy", 0.1, 2400, .10, False, 4),
    ("sort incoming mail", 9000, 1.5, .85, True, 1),
    ("answer 'where is my order?'", 4000, 4, .80, True, 2),
    ("negotiate with suppliers", 12, 180, .20, False, 5),
    ("fill in the return form", 1500, 6, .70, True, 2)]
def value(i): name, n, minutes, share, check, harm = i; return n * minutes * share / 60 / harm * (1 if check else 0.3)
for i in sorted(ideas, key=value, reverse=True):
    print(f"{i[0]:<30}{i[1] * i[2] * i[3] / 60:>6.0f} hours a month   points {value(i):>6.1f}")
```

The boring tasks win: **frequent, short, checkable, harmless**. The strategy paper comes last, although every presentation begins with it.

## The point about time

::: hand What remains of five minutes?
200 employees save 5 minutes a day each. 22 working days. The system costs 6 lakh rupees a month. One hour of work costs 500 rupees. Is it worth it?
---
200 × 5 × 22 / 60 = **367 hours** = 1.8 lakh rupees. So at first sight, no. And even these 1.8 lakh only exist on paper, since five minutes disappear in the day. If on the other hand **one** task disappears completely, for example the return form with 105 hours a month in **one** team, then this team can take on something else. Concentrated time counts, scattered time does not.
:::

## Stopping is a skill

Before you begin, write on one page: "We stop if by 1 April fewer than 50 people a week use it, or the cost per case is above 12 rupees." Then stopping in April is not a defeat but the carrying out of a plan. The team is free for the next idea, and has learned something.

::: predict A competitor announces: "80% of our customer questions are answered by AI." Your boss wants that as well. What do you ask?
---
What counts as "answered"? That a text was sent, or that the customer did not come back within a week? How high was the number before, with the old search page? How satisfied are those 80%? What happens to the other 20%, do they reach a person? Announcements count the easy thing. You should count [finished tasks](@agent-cost).
:::

::: exercise Your list
Write down ten tasks of your week with frequency and duration. Rate them as above. Which one wins? Was it the one you would have chosen at first?
---
Usually not. The first choice is often the most annoying one, not the most frequent. If the winner is also harmless and checkable, build it, this week, with the simplest means. A small thing that is used beats a large one that is planned.
:::

::: quiz Which task is best suited as the first?
- [x] Frequent, short, easy to check, harmless if wrong
- [ ] Rare, long, important to the management
- [ ] The one that shows best what AI can do
---
With the first one you learn how to operate it. So it should forgive mistakes.
:::

::: recap
- One in five succeeds. The model is rarely the reason.
- Measure before you start.
- Frequent, short, checkable, harmless.
- Fix the condition for stopping on the first day.
:::
