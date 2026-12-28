---
title: What sovereign AI means
lead: "A word that governments, companies and sellers of chips all use, and all mean something different by. We make it practical with one question. Who can switch it off, read it, or change its rules?"
---
## A story to start with

Your hospital uses an AI service that writes letters. It works well for two years. Then one of these things happens:

- The provider doubles the price, or removes the model you tested with.
- A court in another country orders the provider to hand over data.
- A government forbids exports to your country.
- A cable is cut, and the data centre is far away.

None of these is a technical fault of yours. All of them stop your letters. **Sovereignty** is the ability to **go on and decide for yourself** when something like this happens.

```sketch w=600 h=210 alt="A lamp stands for your service. Four hands reach for the switch: provider, foreign court, export rule, broken cable. The question is who holds the switch."
box(236,70,130,66,'your\nservice',{c:'heap',fill:'heap',tc:'ink',size:19}); [['provider: price, model',14,20,'own'],['foreign court: data',14,150,'mut'],['export rules: chips',420,20,'mut'],['cable, power',420,150,'soft']].forEach(([t,x,y,c],i)=>{box(x,y,166,40,t,{c,tc:'ink',size:15.5}); arrow([i<2?184:416,y+20],[i<2?232:370,i%2?122:84],{c})}); text(300,200,'who can switch it off?',{size:18,c:'soft',anchor:'middle'})
```

## No agreed definition

This is not only an impression. The World Economic Forum writes: "Sovereignty has no single definition." ([WEF](https://www.weforum.org/stories/digital-trust-and-safety/ai-sovereign-resilience), October 2026) Stanford's AI institute compares the search for one with nailing jelly to a wall. ([HAI](https://hai.stanford.edu/news/ai-sovereigntys-definitional-dilemma), February 2026) [[documented]] What people mean depends on who is speaking:

| Who | Means mainly |
|---|---|
| A maker of chips | Your own computers in your own country |
| A government | Own languages, own ability, less dependence |
| The European Union | Own law, own control, own supply chain |
| A company | No provider can hold me hostage |
| Researchers | Choosing **which** dependencies I accept |

The last line is the most useful. The research institute Brookings calls full independence at all levels practically out of reach for almost any country, and speaks of **managed interdependence**. ([Brookings](https://www.brookings.edu/wp-content/uploads/2026/02/20260217_AI_sovereignty_final.pdf), February 2026) [[assessed]]

## Four kinds of control

This list from the same WEF article turns a big word into questions that can be answered:

1. **Territorial**: where are data and computers?
2. **Operational**: who runs it, who has the administrator's password?
3. **Technological**: who owns the technology, and may I go on using it without them?
4. **Legal**: whose courts can give orders?

```python run type
QUESTIONS = {"territorial": "Are data and computers in my country?", "operational": "Do my own people run it?",
             "technological": "Can I go on if the maker stops?", "legal": "Can only my country's courts give orders?"}
services = {
    "foreign API, data abroad":            [0, 0, 0, 0],
    "foreign provider, region in India":   [1, 0, 0, 0],
    "Indian cloud, foreign closed model":  [1, 1, 0, 0],
    "Indian cloud, open model":            [1, 1, 1, 1],
    "own cellar, open model":              [1, 1, 1, 1]}
print(f"{'':<38}" + "".join(f"{q[:5]:>7}" for q in QUESTIONS))
for name, answers in services.items():
    print(f"{name:<38}" + "".join(f"{'yes' if a else 'NO':>7}" for a in answers) + f"   {sum(answers)} of 4")
```

The entries are simplified. Real contracts can move a "no" towards a "yes" and the other way round. Look at the second row: **a region in India gives one of four**.

::: predict The last two rows have the same result. Are they really equal?
---
In these four questions, yes. But both use chips from abroad, power from a grid, and an open model that may have been trained elsewhere. The table does not ask about that. There are more [layers](@layers). And the own cellar has a new risk: **you** are the only one who can repair it at night.
:::

## What it is not

- **Not the same as secure.** An own server with a bad password is sovereign and open to everyone.
- **Not the same as good.** An own model that answers wrongly helps nobody.
- **Not a yes or no.** It has [degrees](@degrees).
- **Not free.** We will [calculate](@sov-cost) it.

::: exercise Your four answers
Take a digital service on which you depend (mail, payment, code store). Answer the four questions.
---
With most private mail services: territorial unknown, operational no, technological partly (you can export and move, if your address is on your own domain), legal no. You notice: for many things, a "no" is completely fine. Sovereignty is only worth its price where a stop would really hurt.
:::

::: quiz Which question describes sovereignty best?
- [ ] Is the software made in my country?
- [x] Who can switch it off, read it or change its rules, without asking me?
- [ ] Is it more expensive?
---
Origin can be part of the answer. It is not the question.
:::

::: recap
- Being able to go on and decide yourself when others change something.
- No agreed definition: ask what is meant.
- Four kinds of control: place, operation, technology, law.
- It is about choosing dependencies, not about having none.
:::
