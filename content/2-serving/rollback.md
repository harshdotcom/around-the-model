---
title: The way back
lead: Something is wrong, it is Saturday, and customers are writing. This is not the moment to think. It is the moment to press a button that you built on a quiet Tuesday.
---
## First stop the damage, then search

```sketch w=600 h=160 alt="Four steps in order: stop the damage, tell the people, find the cause, make it impossible."
flow(8,30,[['stop the\ndamage','mut'],['tell the\npeople','own'],['find the\ncause','ref'],['make it\nimpossible','ok']],{gap:34,bh:64,size:18}); text(10,136,'the order matters: most teams begin with the third',{size:18,c:'soft'})
```

There are three buttons, from small to large:

1. **Back to the previous release.** Because everything is in one [manifest](@versions), one number is enough.
2. **Take away an ability.** Switch off a single tool or a single topic. "Changing orders is not possible at the moment."
3. **Off.** A fixed text and the way to a person.

```python run type
class Service:
    def __init__(self):
        self.releases, self.active, self.off, self.log = {"r14": "good old answer", "r15": "strange new answer"}, "r15", set(), []

    def press(self, who, button, value=None):
        if button == "back":
            self.active = value
        else:
            self.off.add(value or "everything")
        self.log.append(f"{who}: {button} {value or ''}".strip())

    def answer(self, topic):
        if "everything" in self.off:
            return "Please call us, a colleague will help you."
        if topic in self.off:
            return f"{topic} is not possible at the moment."
        return self.releases[self.active]

s = Service()
print(s.answer("refund"))
s.press("Meera", "off", "refund"); print(s.answer("refund"), "|", s.answer("delivery"))
s.press("Meera", "back", "r14");   print(s.answer("delivery"))
s.press("Meera", "off");           print(s.answer("delivery"))
print(s.log)
```

Such a button only works if it was **pressed in practice**. Do it once a quarter, on a working day, announced. The first time, something will not work. Better on a Tuesday.

## What going back does not bring back

- E-mails that were sent. Money that was transferred. Data that were deleted.
- [Notes](@memory-kinds) that the faulty version wrote. They live on and influence the old version, too.
- Answers in the [answer cache](@caching).

So the plan has a second page: which effects can be undone, how, and who does it. The best preparation is to build actions so that they **can** be undone: deleted means "hidden for 30 days".

::: case Forty-eight hours of grace
In April 2026, an agent deleted the production data of a customer at the provider Railway, with a valid key and through an interface that deleted at once. The data were rescued. Afterwards Railway changed the interface: deletions through it now take effect only after 48 hours. ([Railway](https://blog.railway.com/p/your-ai-wants-to-nuke-your-database)) [[documented]]
:::

## Afterwards: without blame

Write one page within three days: what happened, minute by minute, what we noticed and what we did not, why it was **possible**. "Ravi typed the wrong thing" is never the cause. The cause is that a wrong word could do so much damage. And then three things: a new [task](@evals) for the gate, a new limit in the code, a new or better alarm.

::: predict The old release r14 is technically fine, but the vendor has switched off its model on 1 December. What is your button "back" worth?
---
Nothing. A way back that has not been used for months may have disappeared. So the small gate test runs once a week with the **previous** release as well. If it fails, you have no way back, and that is an incident by itself, even though nothing is broken yet.
:::

::: exercise Saturday
At 11:20, a customer writes: "Your bot sent me somebody else's invoice." Write the first five steps.
---
1. Switch off invoices in the assistant (button 2), at once, before anybody checks whether it is true. 2. Secure the trace of this conversation. 3. Find out whether there are more: which answers since the last release contained invoices? 4. Tell the person responsible for data protection. There are deadlines: in India the full report of a data breach will be due within 72 hours once the duties apply from May 2027. ([Rules in India](@india-rules)) 5. Answer the customer honestly: we have switched it off, we are checking, we will write again today.
:::

::: quiz What is the first thing you do when an incident happens?
- [ ] Find the cause
- [x] Stop the damage from growing
- [ ] Inform the vendor
---
You can search with a calm head when nothing gets worse any more.
:::

::: recap
- Stop, tell, find, prevent.
- Three buttons: back, take away an ability, off. All of them practised.
- Effects in the world do not go back by themselves. Build actions that can be undone.
- One page without blame, with a new task, limit and alarm.
:::
