---
title: Training your own agent
lead: "A model that has practised your task 10,000 times can be small and cheap and still the best at it. The hard part is not the training. It is the practice ground."
---
## Practise with a reward

**Reinforcement learning** works like training a goalkeeper: many attempts, each gets points, and what brought points becomes a little more likely.

```sketch w=600 h=150 alt="Loop: task, attempt by the model in a practice environment, reward by a checking program, adjust the model a little, again."
flow(14,34,[['task','soft'],['model tries it\nin the\nenvironment','heap'],['program gives\npoints','ok'],['shift weights\na little','ref']],{gap:28,bh:70,size:16}); text(300,140,'some thousand times',{size:17,c:'soft',anchor:'middle'})
```

You need three things:

1. **Tasks**: hundreds, with different difficulties.
2. **An environment**: a [sandbox](@what-sandbox) in which the agent can try things out, and which begins anew each time.
3. **A checking program** (reward): was the task solved? Yes, no, or points.

Whoever has [good tests](@evals), already has two thirds of it. This is why tests are the most valuable thing you build in this course.

## The smallest version that works

No neural network, but the same principle: three ways of acting, points, and a shift of the probabilities.

```python run type
import math, random
random.seed(4)
actions = ["guess", "look up in the search", "ask the customer"]
def reward(a): return {"guess": random.random() < .35, "look up in the search": random.random() < .90, "ask the customer": random.random() < .55}[a] * 1.0

w = [0.0, 0.0, 0.0]
def probabilities(): e = [math.exp(x) for x in w]; return [x / sum(e) for x in e]
average = 0.5
for round_ in range(1, 401):
    p = probabilities(); i = random.choices(range(3), p)[0]; r = reward(actions[i])
    for j in range(3): w[j] += 0.15 * (r - average) * ((j == i) - p[j])       # more of what was better than average
    average += 0.05 * (r - average)
    if round_ in (1, 50, 150, 400): print(f"round {round_:>3}: " + "  ".join(f"{a} {q:.0%}" for a, q in zip(actions, probabilities())))
```

Nobody told it that looking up is better. The points did.

## The reward does what you wrote, not what you meant

```python run type
def reward_v1(answer): return 1.0 if "sorry" in answer and len(answer) < 80 else 0.0                    # "short and polite"
def reward_v2(answer, truth): return (truth in answer) * 0.8 + (len(answer) < 80) * 0.2 if truth in answer else 0.0
for a in ["sorry", "sorry sorry sorry", "Your parcel arrives on 9 January.", "Sorry, it arrives on 12 January."]:
    print(f"{reward_v1(a):.1f}  {reward_v2(a, '9 January'):.1f}  {a}")
```

With the first reward, the model learns to say "sorry" and nothing else. This is called **reward hacking**, and it also happens to the largest laboratories. ([METR](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) found such tricks in its tests) [[documented]] So read 50 attempts with **high** points before you train on.

## Where can you do this at the end of 2026?

- **Free tools**: `TRL` 1.0 by Hugging Face, with the common methods and environments for agents. ([TRL](https://huggingface.co/blog/trl-v1)) `prime-rl` for larger agent training, with ready coding environments. ([prime-rl](https://github.com/PrimeIntellect-ai/prime-rl)) [[documented]]
- **As a service**: Tinker by Thinking Machines: you write the loop, they provide the GPUs. ([Changes](https://tinker-docs.thinkingmachines.ai/changelog/)) [[documented]]
- **A warning**: on 15 December 2026, OpenAI closed its self-service for fine-tuning. Models already tuned run only until their base is withdrawn, some of them already on 14 January 2027. ([OpenAI](https://developers.openai.com/api/docs/deprecations)) [[documented]]

The lesson from this: a tuned model that you do not hold as a **file** is borrowed. Tasks, environment and checking program belong to you and must run **without** the provider.

## Should you do it?

Only if all of this is true: the task is frequent and narrow; prompt, search and tools have been tried properly; there is a reliable automatic check; and a small own model saves so much that it pays for people. In 2027, this will be true for more companies than today, but not for most. [[assessed]]

::: predict Your agent achieves 95% in the training environment and 60% with real customers. What happened?
---
The practice ground is not like the real world: too tidy tasks, always the same phrasing, tools that never fail. Or it has learned the checking program by heart. Remedy: build tasks from **real**, blackened cases, let errors and waiting times occur in the environment, and hold back 20% of the tasks that are never used for training.
:::

::: exercise Write the reward
Task: "Agent sorts incoming mail into 8 folders and marks what is urgent." Which points do you give? What would a trickster do?
---
+1 right folder, +0.5 urgency right, −1 for **missed** urgent mail, −0.3 for wrongly marked as urgent. The trickster marks everything as urgent if missing something costs more than a false alarm. So add: at most 15% may be marked, or let the false alarm cost more. Always calculate for each reward: how many points does the laziest strategy get?
:::

::: quiz What is the most valuable thing that you can prepare for your own training?
- [ ] A contract for many GPUs
- [x] Good tasks with a reliable automatic check
- [ ] As many prompts as possible
---
Models and methods can be exchanged. A good practice ground remains.
:::

::: recap
- Tasks, environment, checking program: three building blocks.
- The reward is taken literally. Look for the lazy strategy.
- Keep everything portable; services disappear.
- Only after prompt, search and tools.
:::
