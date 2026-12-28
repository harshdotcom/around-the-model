---
title: The KV cache by hand
lead: Every token of every running conversation occupies memory. Often this, and not the model, decides how many people you can serve.
---
## What is stored

From [Attention](@attention): the server keeps a **key** and a **value** for each token, for each layer. So for one token:

**bytes = 2 × layers × KV heads × size of one head × bytes per number**

The 2 stands for key and value. The other numbers are in the file `config.json` of every open model.

```sketch w=600 h=200 alt="One token occupies a block of layers times heads, once for keys and once for values."
text(10,28,'one token',{size:20,c:'heap'}); for(let l=0;l<5;l++){ for(let h=0;h<6;h++){ box(20+h*30,44+l*26,26,22,'',{c:'own',fill:'own'}); box(260+h*30,44+l*26,26,22,'',{c:'ref',fill:'ref'}) }} text(106,192,'keys',{size:18,anchor:'middle',c:'own'}); text(346,192,'values',{size:18,anchor:'middle',c:'ref'}); arrow([460,48],[460,168],{both:true,c:'soft'}); text(472,112,'layers',{size:18,c:'soft'}); text(225,112,'+',{size:26,anchor:'middle'})
```

::: hand Granite 4.1 8B
Its [configuration](https://huggingface.co/ibm-granite/granite-4.1-8b/raw/main/config.json) says: 40 layers, 8 KV heads, 4,096 numbers over 32 heads, so 128 per head. 2 bytes per number. How much does one token need? And a conversation of 16,000 tokens?
---
2 × 40 × 8 × 128 × 2 = **163,840 bytes = 160 KiB** per token. × 16,000 = 2.62 billion bytes = **2.6 GB** per conversation.
:::

Now compare: the model itself needs 16 GB at 16 bits. **Six** such conversations are as large as the whole model.

```python run type
def per_token(layers, kv_heads, head_size, bytes_each=2):
    return 2 * layers * kv_heads * head_size * bytes_each

models = {"Granite 4.1 8B": (40, 8, 128), "Sarvam-30B": (19, 4, 64), "Qwen3.6-27B, naive": (64, 4, 256)}
for name, shape in models.items():
    b = per_token(*shape)
    print(f"{name:<20}{b / 1024:>6.0f} KiB per token,{b * 16_000 / 1e9:>6.2f} GB per 16,000 tokens")

free = 80 * 0.9 - 16                       # a card with 80 GB, 90% used, Granite at 16 bits
chat = per_token(*models["Granite 4.1 8B"]) * 16_000 / 1e9
print("Granite conversations on an 80 GB card:", int(free / chat))
```

Look at the second row. Sarvam's model has far more parameters than Granite, but needs only an eighth of the memory per token. **The size of a model tells you nothing about its cache.** You have to look at the layers and the KV heads.

## Models that save

The number of KV heads used to be as large as the number of all heads. Newer models share: several heads use the same keys and values (**grouped-query attention**). Granite has 32 heads, but only 8 for KV: a quarter of the memory.

Many models of 2026 go further. In Qwen3.6-27B only every fourth layer keeps a full cache, so the true need is about a quarter of the "naive" row above. DeepSeek V4 compresses so strongly that the simple formula does not apply at all; its paper speaks of a tenth of the predecessor's cache at a million tokens. ([Paper](https://huggingface.co/papers/2606.19348.md)) [[reported]]

::: trap So use the formula as an upper limit
If the configuration mentions "sliding window", "linear attention", "latent" or "compress", the cache is smaller than computed. Then start the server with your lengths and read what it reports.
:::

## What you can do yourself

| Lever | Effect |
|---|---|
| Limit the length per conversation | Directly proportional |
| Shorter prompts | Directly proportional, and faster too |
| Store the cache at 8 instead of 16 bits | Half. Test the quality |
| Share a common beginning between users | The rules are stored only once ([paged cache](@paged-cache)) |

::: exercise A million tokens
A sales page says: "Context of one million tokens!" You want to use Granite's shape (160 KiB per token) with one million. How much memory for one single conversation?
---
163,840 × 1,000,000 = 164 GB. That is two large cards for **one** user. A long context is a possibility, not a present. This is the reason why models with a long context have such unusual shapes.
:::

::: quiz Your server has room for 20 conversations of 16,000 tokens. You allow 32,000. What happens?
- [ ] Nothing, the memory is only used if needed
- [x] It has room for only 10 full ones, and the others must wait or are thrown out
- [ ] The answers get better
---
Modern servers assign the memory in pieces, as needed. But when many conversations are really long, the sum counts.
:::

::: recap
- Bytes per token = 2 × layers × KV heads × head size × bytes.
- A few long conversations can need more memory than the model.
- Parameters say nothing about the cache. The configuration does.
- For newer models the formula is an upper limit.
:::
