---
title: Fewer bits, nearly the same model
lead: Rounding the weights makes a model four times smaller and faster. How it is done decides whether it still thinks clearly.
---
## Rounding with a ruler

Take a list of weights between −1 and 1. With 4 bits you have only 16 different values. So choose a **scale**, divide, round to a whole number, and store the small number. To read it, multiply by the scale again. This is **quantisation**.

```python run type
import random
random.seed(1)
weights = [random.gauss(0, 0.2) for _ in range(64)]
weights[10] = 1.9                                   # one unusually large weight

def rounded(values, bits):
    steps = 2 ** (bits - 1) - 1                     # 4 bits: from -7 to 7
    scale = max(abs(v) for v in values) / steps
    return [round(v / scale) * scale for v in values]

def error(a, b):
    return sum(abs(x - y) for x, y in zip(a, b)) / len(a)

print("one scale for all, 8 bits:", round(error(weights, rounded(weights, 8)), 4))
print("one scale for all, 4 bits:", round(error(weights, rounded(weights, 4)), 4))
groups = [weights[i:i + 16] for i in range(0, 64, 16)]
print("a scale per 16,   4 bits:", round(error(weights, [v for g in groups for v in rounded(g, 4)]), 4))
```

With one scale, a single large weight spoils the ruler for all others: its steps get so wide that most small weights become zero. With a separate scale for each small **group**, only one group suffers.

```sketch w=600 h=190 alt="A ruler with wide steps because of one outlier, and four small rulers with fine steps of which only one is coarse."
line(20,50,580,50,{c:'soft'}); for(let i=0;i<8;i++) line(20+i*80,42,20+i*80,58,{c:'mut',sw:2.4}); text(20,30,'one ruler for all: wide steps',{size:18,c:'mut'}); dot(560,50,'mut',13); for(let i=0;i<9;i++) dot(28+i*13,50,'heap',8);
for(let g=0;g<4;g++){ line(20+g*145,130,140+g*145,130,{c:'soft'}); const n=g==3?4:12; for(let i=0;i<=n;i++) line(20+g*145+i*120/n,124,20+g*145+i*120/n,136,{c:g==3?'mut':'ok',sw:2}); } text(20,108,'a ruler for each group: fine steps almost everywhere',{size:18,c:'ok'}); text(20,172,'each ruler costs a few extra bits',{size:17,c:'soft'})
```

The extra rulers cost a little. That is why "4 bits" is really 4.5 to 4.9 bits per weight.

## Names you will meet

- **GPTQ** and **AWQ**: rounding that looks at which weights matter. AWQ protects the roughly 1% most important ones. ([AWQ paper](https://arxiv.org/abs/2306.00978), [GPTQ paper](https://arxiv.org/abs/2210.17323)) [[documented]]
- **FP8** and **NVFP4**: small formats that newer NVIDIA chips can calculate with directly. NVFP4 has one scale per 16 values. NVIDIA reports 1% or less loss for one large model. ([NVIDIA](https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference), 2025) [[reported]]
- **GGUF** is not a method but a **file format**: weights and description in one file, used by llama.cpp and Ollama. In names such as `Q4_K_M`, the 4 stands for about four bits.
- **Quantisation-aware training**: the maker trained the model with rounding in mind. If a maker offers a 4-bit version itself, take that one.

## What do you lose?

::: hand Count the gain
Llama 3.1 8B: 14.96 GiB at 16 bits, 7.95 at Q8_0, 4.58 at Q4_K_M. How many times smaller is the last one, and how many bits per weight is that?
---
14.96 / 4.58 = **3.3 times**. 16 / 3.3 = **4.9 bits**. The table gives 4.89.
:::

The rules most people find in practice:

- 8 bits: hardly any difference.
- About 4 bits with a good method: small losses, often first in long calculations, rare languages and long chains of steps.
- Below 4 bits: clearly worse. A **larger** model at 4 bits is usually better than a small one at 16 bits with the same memory.

These are experiences and not laws. The losses hit exactly what general tests hardly check: your language and your special task. So run your own [eval](@evals) with the version you will really use.

::: trap Same name, other model
"We use Llama 70B" can mean the original at 16 bits or a copy that a stranger has rounded to 3 bits. Some cheap providers do not say which. Ask for the number of bits, and write it into your [version list](@versions).
:::

::: exercise Choose
One card with 24 GB. You want to serve 10 short conversations at once (4 GB of cache together). Option A: 8B at 16 bits. Option B: 27B at 4.5 bits. Option C: 14B at 8 bits. What fits?
---
A: 16 + 4 = 20 GB, fits. B: 27 × 4.5 / 8 = 15.2 + 4 = 19.2 GB, fits (if the cache is really only that large). C: 14 + 4 = 18 GB, fits. All three fit, so your test decides about quality. Speed limit: active bytes 16, 15.2 and 14 GB, so all similar. B is the first candidate to try.
:::

::: quiz Why does one large weight disturb the rounding of all others?
- [x] It stretches the ruler, so the steps become too wide for the small ones
- [ ] It needs more bits
- [ ] It is always wrong
---
Hence the small groups, each with its own ruler.
:::

::: recap
- Divide by a scale, round, store small numbers.
- Small groups with their own scale keep the error low.
- 4 bits means about 4.5 to 4.9 with extras.
- Test your own task in the version you really run.
:::
