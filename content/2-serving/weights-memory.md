---
title: How much memory do the weights need?
lead: Parameters times bits, divided by eight. With this one line you can tell from a model's name whether it fits into your computer.
---
## What is in the file

A model is a very long list of numbers, the **weights** or **parameters**. "8B" in a name means about 8 billion (in English: billion, 10⁹) of them. To write one new token, the chip has to go through the weights. So they must lie in fast memory, all of them.

How many bytes? That depends on how precisely each number is stored:

| Name | Bits per number | 8 billion need |
|---|---|---|
| FP32 | 32 | 32 GB |
| FP16, BF16 | 16 | 16 GB |
| FP8, INT8 | 8 | 8 GB |
| 4 bits | about 4 to 5 with extras | 4 to 5 GB |

**GB = billions of parameters × bits / 8.** You can do that in your head.

```sketch w=600 h=180 alt="Three bars for the same model of 8 billion parameters: 16 bits 16 GB, 8 bits 8 GB, 4 bits 4.5 GB, and a line at 12 GB for a small graphics card."
bars(10,20,[['16 bits',16,'16 GB','heap'],['8 bits',8,'8 GB','heap'],['4 bits',4.6,'about 4.6 GB','heap']],{lw:90,bw:380,rh:44,max:16}); line(385,10,385,160,{c:'mut',sw:3}); text(392,172,'a card with 12 GB',{size:17,c:'mut'})
```

::: hand Three models
How many GB? (a) 70 billion at 16 bits. (b) The same at 4.5 bits. (c) A trillion parameters at 8 bits.
---
(a) 70 × 2 = **140 GB**. (b) 70 × 4.5 / 8 = **39 GB**. (c) 1,000 × 1 = **1,000 GB**, a terabyte. That is seven to ten of the large chips only to hold it.
:::

```python run type
def weights_gb(billions, bits):
    return billions * bits / 8

for name, billions, bits in [("8B at 16 bits", 8, 16), ("70B at 16 bits", 70, 16), ("70B at 4.5 bits", 70, 4.5), ("1000B at 8 bits", 1000, 8)]:
    print(f"{name:<16}{weights_gb(billions, bits):>7.1f} GB")

file_gib = 14.96                               # Llama 3.1 8B at 16 bits, as llama.cpp lists it
print("a real file:", round(file_gib * 2**30 / 1e9, 1), "GB")
```

The real file fits the rule. ([llama.cpp's table](https://raw.githubusercontent.com/ggml-org/llama.cpp/HEAD/tools/quantize/README.md)) [[documented]]

::: trap GB and GiB
A gigabyte (GB) is 10⁹ bytes. A gibibyte (GiB) is 2³⁰ = 1.074 × 10⁹. Data sheets use the first, many programs show the second. A difference of 7% decides sometimes whether it fits.
:::

## Weights are not all

You also need room for:

- the [KV cache](@kv-cache) of all running conversations, often as much again,
- a few hundred megabytes to some gigabytes for the program itself.

::: idea Rule of thumb
If the weights fill more than about two thirds of the memory, there is little room left for conversations. The model will start, and then be slow or refuse long texts.
:::

::: predict Your Mac has 16 GB of memory in total. Which models can you try?
---
The system and your programs need 6 GB or more. That leaves about 10. Weights up to about 6 or 7 GB: at 4.5 bits that is 6.5 × 8 / 4.5 ≈ 11 to 12 billion parameters. So an 8B model at 4 bits (4.6 GB) is comfortable, and a 27B model (15 GB) is hopeless.
:::

::: exercise Read a name
"Qwen4-35B-A3B" is on a download page. How much memory at 4.5 bits, and what might A3B mean?
---
35 × 4.5 / 8 = 19.7 GB for 35 billion. "A3B" means that only 3 billion are **active** per token. That makes it fast, but it does not make it small: all 35 must be in memory. ([Experts](@experts)) And then read the page to the end: this model also has 20 billion parameters for looking up word groups, so 57 billion are stored. ([Model page](https://huggingface.co/Qwen/Qwen4-35B-A3B)) [[documented]] The name is a hint, the size of the file is the truth.
:::

::: quiz A model has 32 billion parameters at 8 bits. How much memory do the weights need?
- [ ] 256 GB
- [x] 32 GB
- [ ] 4 GB
---
At 8 bits, one parameter is one byte. This is the easiest case to remember. Everything else is half of it or twice as much.
:::

::: recap
- GB = billions × bits / 8.
- At 8 bits, billions of parameters are gigabytes.
- Leave at least a third of the memory for conversations.
- GB and GiB differ by 7%.
:::
