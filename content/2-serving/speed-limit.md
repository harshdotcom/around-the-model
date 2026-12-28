---
title: The speed limit
lead: Before you measure anything, you can compute how fast a model can write at most. If a promise is above this line, it is wrong.
---
## Every token reads the whole model

To write one token, the chip must bring all active weights from memory to its calculating units. That takes time: bytes divided by the **bandwidth** of the memory.

**tokens per second ≤ bandwidth / bytes of the active weights**

```sketch w=600 h=160 alt="A large tank called memory is connected to the chip by a pipe. The width of the pipe is the bandwidth, and the whole model must flow through it for each token."
box(20,30,170,100,'memory\n16 GB of weights',{c:'heap',fill:'heap',tc:'ink',size:17}); shape('rectangle',[190,62,190,36],{c:'own',fill:'own'}); text(285,86,'3,350 GB per second',{size:16,anchor:'middle'}); box(380,30,120,100,'chip',{c:'ref',fill:'ref',tc:'ink'}); arrow([504,80],[556,80]); text(530,66,'token',{size:17,c:'heap',anchor:'middle'})
```

::: hand Three machines
An 8B model at 16 bits (16 GB). (a) An H100 card with 3,350 GB/s. (b) A Mac with an M5 Max chip, 614 GB/s. (c) An M6 Mac mini, 170 GB/s, with the model at 4.6 GB instead.
---
(a) 3,350 / 16 = **209** tokens per second. (b) 614 / 16 = **38**. (c) 170 / 4.6 = **37**. The small Mac with the small version is as fast as the big one with the large version. Fewer bits make not only the file smaller, but also the writing faster.
:::

```python run type
chips = {"H100": 3350, "B200": 8000, "DGX Spark": 273, "Mac M5 Max": 614, "Mac M6": 170}
def limit(gb_per_second, active_billions, bits):
    return gb_per_second / (active_billions * bits / 8)

print(f"{'':<12}{'8B, 16 bit':>12}{'8B, 4.6 bit':>13}{'70B, 4.6 bit':>14}")
for chip, bandwidth in chips.items():
    print(f"{chip:<12}{limit(bandwidth, 8, 16):>12.0f}{limit(bandwidth, 8, 4.6):>13.0f}{limit(bandwidth, 70, 4.6):>14.0f}")
```

Bandwidths come from the makers: [H100](https://www.nvidia.com/en-us/data-center/h100.html), [B200](https://www.nvidia.com/en-us/data-center/dgx-b200.md), [DGX Spark](https://docs.nvidia.com/dgx/dgx-spark/hardware.html), [M5 Max](https://apple.com/newsroom/2026/03/apple-debuts-m5-pro-and-m5-max-to-supercharge-the-most-demanding-pro-workflows/), [M6](https://apple.com/newsroom/2026/08/apple-introduces-m6-and-m5-ultra-for-a-big-leap-in-performance-and-ai-compute). [[documented]] The table does not ask whether it **fits**: 70B at 4.6 bits is 40 GB, too much for a Mac with an M6.

## The limit is for one user

Here is the good news. Once the weights have come through the pipe, you can use them for **many** conversations at once. Bringing them costs the same for one token as for one token each in 50 conversations.

```python run
bandwidth, weights = 3350, 16          # GB/s, GB
cache_per_chat = 0.6                   # GB of KV cache that must be read per token and chat
for chats in [1, 8, 32, 64]:
    step = (weights + chats * cache_per_chat) / bandwidth
    print(f"{chats:>3} chats: each gets {1 / step:4.0f} tokens/s, together {chats / step:6.0f}")
```

One user alone uses the machine badly. That is the reason why hosted models are so cheap, and why your own server is only worthwhile when it is **busy**. This one table explains half of the economics of AI. ([Batching](@batching), [Rent or own](@api-or-own))

::: predict A seller promises 400 tokens per second for one user with a dense 70B model at 8 bits on one H200 (4,800 GB/s). Possible?
---
4,800 / 70 = 69. So not directly. It is possible only with a trick: [speculative decoding](@speculative), only few [active](@experts) weights, or the number means all users together. Ask which one.
:::

::: exercise Which data?
You want to buy a computer for local models. The advert praises "120 trillion operations per second". Which number do you look for instead?
---
Memory size (does it fit?) and memory bandwidth in GB/s (how fast does it write?). The operations per second matter for **reading** long prompts, see [prefill](@prefill-decode).
:::

::: quiz Which change makes writing faster for a single user?
- [ ] More users at the same time
- [x] Fewer bits per weight
- [ ] A larger context
---
Fewer bytes per token through the same pipe. More users increase the total, not the speed of one.
:::

::: recap
- For each token, all active weights pass through the memory's pipe.
- Limit for one user = bandwidth / bytes of the active weights.
- Many conversations share one passage. That is where the efficiency is.
- Use the limit to check promises.
:::
