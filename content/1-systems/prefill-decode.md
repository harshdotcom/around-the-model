---
title: Read fast, write slowly
lead: A request has two phases that behave like two different machines. Once you see them, you can predict speed, price and what to improve.
---
## Two phases

**Prefill** is reading. All input tokens are known already, so the hardware works on many at once. **Decode** is writing. Each token waits for the one before.

```sketch w=600 h=200 alt="A time line: first a block called prefill in which 2,000 tokens are read together, then many small blocks called decode, one token each."
box(20,60,150,60,'prefill',{c:'ref',fill:'ref',tc:'ink'}); text(95,144,'2,000 tokens at once',{size:16,anchor:'middle',c:'soft'}); for(let i=0;i<12;i++) box(180+i*33,60,27,60,'',{c:'heap',fill:'heap'}); text(375,144,'decode: one token after the other',{size:16,anchor:'middle',c:'soft'}); line(174,34,174,128,{c:'own',sw:2.4}); text(180,40,'first token arrives',{size:17,c:'own'}); arrow([20,176],[580,176],{c:'soft'}); text(20,196,'time',{size:15,c:'soft'})
```

The two phases are limited by different things:

- Prefill is a lot of computing on a few long lists. It is limited by how fast the chip can **calculate**.
- Decode does little computing per step, but for every token the whole model has to be read from memory. It is limited by how fast **memory** can deliver. ([The speed limit](@speed-limit))

## A small time model

Two numbers describe a server: how many tokens per second it reads, and how many it writes for one user.

```python run type
def seconds(tokens_in, tokens_out, read_speed=5000, write_speed=50):
    prefill = tokens_in / read_speed
    decode = tokens_out / write_speed
    return prefill, decode

for name, i, o in [("short chat", 500, 200), ("summary", 20000, 300), ("write code", 3000, 2000), ("yes or no", 3000, 1)]:
    p, d = seconds(i, o)
    print(f"{name:<11} reads {p:4.1f} s, writes {d:5.1f} s, total {p + d:5.1f} s")
```

The speeds here are round numbers for practice, not a measurement of a certain server. In [Load test](@load-test) you will measure your own.

::: predict The product team wants the summary to feel faster. Which helps more: a shorter document or a shorter summary?
---
Reading 20,000 tokens takes 4 seconds, writing 300 takes 6. Halving the document saves 2 seconds. Halving the summary saves 3. But before the first word appears, only the reading counts. If people watch the text appear, the document matters more for the **feeling**. Say which of the two you mean before you optimise.
:::

## What this explains

| You notice | Because |
|---|---|
| Output tokens cost about 3 to 5 times as much as input tokens | Writing keeps the machine busy for longer per token |
| Text that was read before is much cheaper | Its keys and values are kept, so prefill is skipped ([caching](@caching)) |
| One huge document slows down other users | Its prefill keeps the chip busy while others wait for their next token |
| Large companies split the two phases over different machines | Each phase wants different hardware ([split serving](@split-serving)) |

::: exercise Find the right lever
A classifier reads 1,200 tokens and answers with one word. It takes 0.3 seconds. A colleague suggests a server that writes twice as fast. What do you say?
---
It will change almost nothing. The answer is one token, so nearly all of the time is prefill. Shorten the input, cache its fixed beginning, or use a smaller model.
:::

::: quiz Which phase is limited by memory speed and not by computing power?
- [ ] Prefill
- [x] Decode
- [ ] Both in the same way
---
That is why the data sheet of a chip shows two numbers, and why the one with "TB/s" decides how fast text appears.
:::

::: recap
- Prefill reads all input at once. Decode writes one token at a time.
- Prefill decides when the first token appears, decode how fast the rest follows.
- They are limited by different parts of the machine.
- Before you optimise, find out which phase takes the time.
:::
