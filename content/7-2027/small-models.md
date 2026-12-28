---
title: Small models, close to you
lead: A model on the telephone costs nothing per question, works without a network and keeps everything to itself. It cannot do everything. The art is to give it the right half.
---
## What is running where today?

- **Telephones**: Google's Gemini Nano has reached more than 140 million devices. Its open relatives, Gemma 4 in the sizes E2B and E4B, run on phones and can call tools. ([Google](https://android-developers.googleblog.com/2026/04/gemma-4-new-standard-for-local-agentic-intelligence.html), April 2026) [[documented]]
- **Apple** gives apps a model on the device and a larger one on its own servers, behind the same interface, and even lets other providers' models in there. ([Apple](https://developer.apple.com/wwdc26/guides/apple-intelligence/)) [[documented]]
- **Laptop**: open models with 1 to 9 billion parameters run through [Ollama](@run-local).

## How large may it be?

```python run type
devices = {"phone, 8 GB": (3.0, 50), "laptop, 16 GB": (9.0, 100), "Mac, 32 GB": (22.0, 200)}      # GB free for the model, GB/s memory speed: rough values
for name, (free, speed) in devices.items():
    print(name)
    for billions in (1, 2, 4, 9, 27):
        gb = billions * 4.5 / 8 * 1.15
        if gb <= free: print(f"   {billions:>2} billion: {gb:>4.1f} GB, at most about {speed / gb:>4.0f} tokens per second")
```

This is the rule from [Reading and writing](@prefill-decode): for each token the whole model is read once, so memory speed divided by size gives the upper limit.

## The team of two

```sketch w=600 h=180 alt="On the device: a small model hears, recognises, blackens names. Only what it cannot do goes to the large model."
box(14,16,300,140,'',{c:'ok'}); text(28,40,'your device',{size:17,c:'ok'}); box(34,56,120,52,'small model',{c:'heap',tc:'ink',size:18}); text(172,70,'sorts, hears,',{size:16}); text(172,90,'fills in, summarises',{size:15}); text(34,138,'names stay here',{size:16,c:'ok'}); arrow([318,82],[420,82],{c:'own'}); text(368,64,'only the',{size:15,c:'own',anchor:'middle'}); text(368,108,'hard part',{size:15,c:'own',anchor:'middle'}); box(424,48,160,70,'large model,\nrented',{c:'heap',fill:'heap',tc:'ink'})
```

```python run type
import re
def small(q):                                            # a stand-in for a small model: answers and says how sure it is
    if re.search(r"open|hours|closed", q): return "Open 10 to 20, closed on Sunday.", 0.97
    if re.search(r"order \d+", q): return "tool: order_status(" + re.search(r"\d+", q)[0] + ")", 0.93
    return "I am not sure.", 0.30
LARGE = lambda q: "[large model answers]"
def ask(q, limit=0.9):
    text, sure = small(q)
    return ("device", text) if sure >= limit else ("cloud ", LARGE(q))
questions = ["When are you open?", "Where is order 1723?", "Compare three novels about Partition for a book club.", "Are you closed on Diwali?"]
for q in questions: print(*ask(q), "<-", q)
```

Look at the last line. "Closed" is recognised, the small model is **sure**, and the answer is wrong: Diwali was asked, not Sunday. The feeling of certainty of small models is unreliable. So measure separately: how often is it wrong **although** it is sure?

## What small ones can do well, and what not

| Well | Badly |
|---|---|
| Sorting into 5 to 20 groups | Long chains of thought |
| Taking fields out of a text | Rare knowledge (it invents things) |
| Shortening, rephrasing | Contradictory instructions |
| Calling one of a few tools | 30 tools at once |
| Speech to text | Small languages, partly |

If a small model is not enough: a narrower task, examples in the prompt, or [fine-tuning](@tune-or-retrieve). A tuned small model for **one** task often beats a large general one, at a fraction of the cost.

## What to expect in 2027

Chips in devices get faster memory, and open small models improve every few months. It is plausible that much of what needs a rented model today will run on the device in two years. [[forecast]] So design your interface in such a way that the place of the model is a **setting**.

::: predict Why is a small model on the device not automatically private?
---
The model sends nothing. But the **app** around it may: logs, error reports, synchronisation with the cloud, or the forwarding of difficult questions. Privacy is a property of the whole way of the data. Switch on flight mode: does it still work, and does it say honestly what it cannot do?
:::

::: exercise An afternoon with a small model
Install Ollama, load a model with 2 to 4 billion parameters, and give it 20 of your real small tasks. Which ones could it take over?
---
Write a table: task, right or wrong, seconds. Usually sorting and shortening are fine, facts are not. If 8 of 20 are reliable, you have found 8 tasks that will cost nothing from now on.
:::

::: quiz What is most dangerous with a small model in front of a large one?
- [ ] It is too slow
- [x] It is sure and wrong, so the question never reaches the large one
- [ ] It needs too much power
---
So measure the errors among the "sure" answers separately.
:::

::: recap
- Free, private, without a network, but limited.
- Memory decides on the size, memory speed on the tempo.
- Small one first, large one for the hard part.
- Check the "sure" answers of the small one.
:::
