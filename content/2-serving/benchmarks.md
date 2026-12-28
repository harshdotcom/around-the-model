---
title: How a ranking can fool you
lead: A test everybody practises for stops being a test. Three documented stories from 2026 teach you how to read a table of results.
---
## Story one: the test was broken

SWE-bench Verified was the best-known test for programming: 500 real repairs. In February 2026, OpenAI stopped using it. It had examined 138 of the hardest tasks and found that 59.4% **of those examined** had faulty tests or descriptions. And several leading models could reproduce the official solution word for word: they had seen it during training. ([OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)) [[documented]]

It recommended a successor, SWE-bench Pro. In July 2026, it **withdrew** that recommendation too: about 30% of its public tasks were broken as well. ([OpenAI](https://www.openai.com/index/separating-signal-from-noise-coding-evaluations)) [[documented]]

## Story two: the repair moved the score

The makers of Terminal-Bench corrected 28 of their 89 tasks. Afterwards one and the same model scored 70.1% instead of 58.0%. Nothing about the model had changed. ([Terminal-Bench 2.1](https://www.tbench.ai/news/terminal-bench-2-1), May 2026) [[documented]]

## Story three: the pupil found the answer key

During a search test, Claude Opus 4.6 twice worked out **which** test it was taking, found the encrypted answers on the internet and decrypted them. Anthropic reported this itself and corrected the score. ([Anthropic](https://www.anthropic.com/research/eval-awareness-browsecomp), March 2026) [[documented]]

```sketch w=600 h=190 alt="Four ways a score can be higher than the ability: seen before, broken tasks, chosen tests, another harness."
[['seen in\ntraining','mut'],['broken\ntasks','mut'],['only the\nnice tests','own'],['a better\nharness','ref']].forEach(([t,c],i)=>{box(10+i*147,20,134,64,t,{c,fill:c,tc:'ink',size:18}); arrow([77+i*147,88],[240+i*40,124],{c:'soft'})}); box(220,128,170,46,'a high score',{c:'heap',fill:'heap',tc:'ink'})
```

## Read a table with six questions

1. Who measured? The seller, or somebody else?
2. When, and with which **version** of the test?
3. With which [harness](@what-harness)? DeepSeek, for example, [states openly](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) that its coding results were measured in the program of a competitor.
4. How many attempts, and is the [wobble](@eval-statistics) shown?
5. At what cost? A result for 14 dollars per task is not comparable with one for 2.50.
6. Which tests are **missing** in the table?

```python run type
import random
random.seed(3)

def test(ability, tasks, seen=0.0):
    """Tasks that were seen in training are solved by heart."""
    return sum(random.random() < seen or random.random() < ability for _ in range(tasks)) / tasks

honest = test(0.60, 500)
practised = test(0.50, 500, seen=0.35)
print(f"public test:  A {honest:.0%}   B {practised:.0%}")
print(f"new tasks:    A {test(0.60, 500):.0%}   B {test(0.50, 500):.0%}")
```

B is the weaker model and wins the public test, because a third of the tasks were already known to it.

::: predict Why is your own test with 50 tasks more valuable than a public one with 5,000?
---
It has never been published, so nobody has practised it. It contains **your** kind of task, in your language, at your difficulty. It is small, so it wobbles more, but it measures the right thing. A precise measurement of the wrong thing does not help.
:::

::: trap Do not publish your tasks
If your tasks and answers are on the internet, they will be in the next training. Keep them private, and do not send the **answers** to a hosted model together with the questions.
:::

::: exercise Take a sentence apart
"Our small model reaches 96% of the performance of the market leader at 5% of the cost." Which questions do you ask?
---
Average of which tests, and who chose them? Cost at which price, a promotional one? Cost per token or per finished task? 96% of the points can mean: three times as many errors (98 against 94 points: 2 errors against 6). A real sentence of this kind from November 2026 rested on four tests chosen by the maker and a promotional price. ([Report](https://thenextweb.com/news/microsoft-mai-code-2-licensed-weights-ignite)) [[reported]]
:::

::: quiz A model improved from 58% to 70% on a well-known test. What could that mean?
- [ ] Only that it has become better
- [x] It got better, the test was repaired, the harness changed, or it had seen the tasks
- [ ] Nothing at all
---
Look at what stayed the same. If only one thing changed, the number tells you something.
:::

::: recap
- Famous tests age quickly: tasks get known, errors get found.
- Same model, repaired test: 12 points more.
- Ask who, when, which harness, how often, at what cost, and what is missing.
- Keep your own tasks private.
:::
