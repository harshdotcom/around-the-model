---
title: The right size for each question
lead: Most questions are easy. Sending all of them to the largest model is like taking a truck to buy bread.
---
## Two ways to use two models

```sketch w=600 h=230 alt="Left, a router looks at the question and sends it to the small or the large model. Right, a cascade: the small model answers first, a check decides, and only failures go to the large model."
text(20,24,'router: decide first',{size:19}); box(20,80,80,48,'router',{c:'ref',fill:'ref',tc:'ink',size:18}); box(170,44,90,44,'small',{c:'heap',fill:'heap',tc:'ink'}); box(170,126,90,44,'large',{c:'heap',fill:'heap',tc:'ink'}); arrow([104,96],[166,68]); arrow([104,112],[166,146]);
text(320,24,'cascade: try, then check',{size:19}); box(320,80,80,48,'small',{c:'heap',fill:'heap',tc:'ink'}); arrow([404,104],[432,104]); box(436,80,70,48,'check',{c:'ok',fill:'ok',tc:'ink',size:18}); arrow([510,92],[560,62],{c:'ok'}); text(544,48,'good',{size:17,c:'ok'}); arrow([471,132],[471,166],{c:'mut'}); box(426,170,90,44,'large',{c:'heap',fill:'heap',tc:'ink'})
```

- A **router** decides **before** the work which model gets the question.
- A **cascade** lets the small one try and passes only failures on.

The router needs to recognise difficult questions. The cascade needs to recognise bad answers. Whichever you can do more reliably tells you which to build.

## Count before you build

```python run type
small, large = 0.0004, 0.0080           # price of one answer
easy = 0.80                             # share of questions the small model gets right

all_large = large
cascade = small + (1 - easy) * large    # small always, large for the rest
router = 0.0001 + 0.75 * small + 0.25 * large

print(f"everything large {all_large:.4f}")
print(f"cascade          {cascade:.4f}   saves {1 - cascade / all_large:.0%}")
print(f"router           {router:.4f}   saves {1 - router / all_large:.0%}")
```

The prices are examples. The structure is general: the saving depends mostly on the share that the small model can do.

::: predict The check in the cascade lets 5% of bad answers through. What does the saving cost you?
---
Quality. Of the 20% that the small model gets wrong, some pass the check and reach the user. In this sum they do not appear at all. So measure three things together: price, speed, **and** the share of right answers of the whole combination.
:::

## A new idea first: less effort

Before you build two models into a system, try the simple alternative. Many models have a setting for how much they think. One strong model with low effort for easy questions may be as cheap as the combination, has only one set of prompts to maintain, and keeps **one** [prefix cache](@caching), which is lost when you change the model in the middle of a conversation.

::: exercise What would you route?
Kaveri Books gets: "Where is my order?" (60%), "Recommend a book like X" (25%), "I want my money back, here is why ..." (15%). Which way does each question take?
---
Order status: no model for the decision, a lookup in the database and a small model for the sentence, or even a template. Recommendation: small model with a search in the catalogue. Money back: large model prepares, a person or a fixed rule decides. The best saving is the question that needs **no** model.
:::

::: quiz When is a cascade better than a router?
- [x] When a bad answer is easy to recognise
- [ ] When the questions are very short
- [ ] When both models cost the same
---
For example code with tests, or a form with a schema. For a free text, recognising a bad answer is as hard as writing a good one.
:::

::: recap
- Router: choose before. Cascade: try and check.
- The share of easy questions decides the saving.
- Judge the combination by price, speed and quality together.
- Try one model with less effort first, and no model where a rule is enough.
:::
