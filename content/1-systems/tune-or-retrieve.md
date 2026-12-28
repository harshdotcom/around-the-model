---
title: Prompt, look up, or train?
lead: Three ways to make a model fit your work. They solve different problems, and the most expensive one is usually chosen for the wrong one.
---
## Three levers

- **Prompt**: tell it what to do, with a few good examples. Minutes.
- **Look up** ([RAG](@rag)): give it the facts at the moment of the question. Days.
- **Train further** (fine-tuning): change the numbers in the model with thousands of examples. Weeks, and again for each new model.

```sketch w=600 h=200 alt="Two questions: does it lack facts, then look them up. Does it lack behaviour, then prompt first, and train only if thousands of examples exist and the prompt is not enough."
box(200,10,200,44,'What is missing?',{c:'soft',tc:'ink'}); arrow([250,56],[130,92]); arrow([350,56],[470,92]); box(30,96,200,44,'facts: look up',{c:'own',fill:'own',tc:'ink'}); box(370,96,210,44,'behaviour: prompt',{c:'ref',fill:'ref',tc:'ink'}); arrow([475,142],[475,162],{c:'soft'}); text(590,184,'not enough, and many examples? train',{size:18,c:'heap',anchor:'end'}); text(30,168,'changes often?',{size:16,c:'soft'}); text(30,190,'must be deleted?',{size:16,c:'soft'})
```

::: idea The rule
**Facts** belong in a search. **Behaviour** belongs in the prompt, and only if that is not enough, into training.
:::

Training on facts works badly: the model mixes them up, cannot name a source, and cannot forget one again. Training on **behaviour** works well: a fixed form, a tone, sorting into your 40 categories, a small model that imitates a large one for one narrow task.

## A small change on top: LoRA

Full training changes every number of the model. **LoRA** leaves the model as it is and learns two thin lists beside each big table, whose product is added. For GPT-3 this meant 10,000 times fewer numbers to train. ([Paper](https://arxiv.org/abs/2106.09685), 2021) [[documented]]

::: hand How much smaller?
One table has 4,096 × 4,096 numbers. LoRA uses two thin ones, 4,096 × 8 and 8 × 4,096. How many numbers are trained, and what share is it?
---
Full: 16,777,216. LoRA: 2 × 4,096 × 8 = 65,536. Share: **0.39%**. One server can keep the big model once and hundreds of such small additions, one per customer.
:::

```python run
size, rank = 4096, 8
full, thin = size * size, 2 * size * rank
print(f"{full:,} against {thin:,}: {thin / full:.2%}")
```

## The hidden price of training

A trained model is a child you have to raise again each time the parent changes. You need the examples, the test, the machine, and a repetition whenever a better base model appears. And hosted offers can end: OpenAI closed its self-service fine-tuning on **15 December 2026**, and tuned versions stop when their base model does. ([Deprecations](https://developers.openai.com/api/docs/deprecations)) [[documented]]

So keep your **examples and tests** in your own hands and in a plain format. They are the valuable part. ([Train your own agent model](@train-agents))

::: predict A company wants to train a model on its 5,000 support answers "so that it knows our products". What will go wrong in six months?
---
The products have changed. The model still answers with the old ones, confidently, and nobody can find and delete the old knowledge inside. What the 5,000 answers are good for: as examples of **tone**, and as a **test**.
:::

::: exercise Choose the lever
(a) The answers are too long. (b) It does not know the new price list. (c) It has to sort 2 million short texts a day into 60 classes, and the large model is too expensive. (d) It sometimes invents order numbers.
---
(a) Prompt with two examples of the right length. (b) Look up. (c) Train a small model on examples the large one has labelled and a person has checked. (d) None of the three: fetch the number from the database and check it in code. ([Structured output](@structured-output))
:::

::: quiz Which task is a good reason for fine-tuning?
- [ ] The model should know this week's opening hours
- [x] A small model should do one narrow, frequent task as well as a large one
- [ ] The model should stop making mistakes
---
Narrow, frequent, stable, with thousands of checked examples.
:::

::: recap
- Missing facts: look up. Missing behaviour: prompt, then perhaps train.
- LoRA trains a thin addition and leaves the big model untouched.
- Trained models age. Examples and tests do not.
- Do the cheap lever first, and measure.
:::
