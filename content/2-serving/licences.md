---
title: Open weights, open source, and the small print
lead: "Open" can mean everything from "do what you like" to "write us an e-mail first". Three questions tell you which one you have.
---
## Three degrees of open

```sketch w=600 h=212 alt="Three boxes: hosted only, you get answers. Open weights, you get the numbers. Open source AI, you also get the code and a description of the data."
[['hosted only','you get answers','dim'],['open weights','you get the numbers','own'],['open source AI','also the recipe:\ncode and data\ndescription','ok']].forEach(([a,b,c],i)=>{box(10+i*197,24,184,54,a,{c,fill:c=='dim'?undefined:c,tc:'ink',size:19}); text(102+i*197,108,b,{size:17,anchor:'middle',c:'soft'})}); arrow([20,200],[580,200],{c:'soft'}); text(300,190,'more that you can check, change and rebuild',{size:16,anchor:'middle',c:'soft'})
```

- **Open weights**: you may download the file and run it. How it was made stays secret.
- **Open source AI**, by the definition of the Open Source Initiative: the weights, the complete code for training and running, and such a detailed description of the data that a skilled person could build something equivalent. And the freedom to use it for **any** purpose. ([Definition 1.0](https://opensource.org/ai/open-source-ai-definition)) [[documented]]

Most "open" models are open weights. Truly open ones exist: [Olmo](https://allenai.org/olmo) by the American institute Ai2 and [Apertus](https://www.cscs.ch/science/computer-science-hpc/2026/apertus-15-building-the-next-generation-of-open-ai-infrastructure) from Switzerland publish data and code too.

For running it in your company, open weights are enough. For the question "what did it learn, and may it do so?", they are not.

## The licences you will meet

| Licence | Models, for example | The clause that matters |
|---|---|---|
| Apache 2.0 | gpt-oss, Gemma 4, Qwen4-35B, Sarvam | Nearly free. Includes a patent licence, which ends if you sue over patents |
| MIT | DeepSeek V4, GLM-5.3-Flash | Nearly free, very short |
| [Llama 4 licence](https://raw.githubusercontent.com/meta-llama/llama-models/main/models/llama4/LICENSE) | Llama 4 | Above 700 million users a month: ask Meta. Show "Built with Llama" |
| [Kimi K3.1 licence](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE) | Kimi K3.1 Pro | Selling it as a service above 20 million dollars in 12 months: contract. Own internal use is free |
| [Modified MIT](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) | Mistral's newer models | Contract for offering it as a service, or above a billion of yearly revenue |

Read in December 2026. [[documented]] The pattern of this year: the **largest** models got special licences that are aimed at competitors who would resell them. Their smaller sisters stayed free.

::: trap A clause for a whole region
The use policy of Llama 4 does not grant the rights to its models with images to companies based in the European Union at all. ([Policy](https://raw.githubusercontent.com/meta-llama/llama-models/main/models/llama4/USE_POLICY.md)) [[documented]] So read not only the licence, but also the documents it points to.
:::

## Three questions

1. **May I use it for what I do**, at the size I will have in three years?
2. **What must I do for it?** Show a name, send a notice, pass on the licence text?
3. **Can the permission end?** With the version I have downloaded, usually not. New versions can come with a new licence.

So keep with every model: the file, its fingerprint, **and a copy of the licence of that day**.

```python run type
import hashlib, json

def record(name, file_bytes, licence_text, source, day):
    return {"name": name, "file": hashlib.sha256(file_bytes).hexdigest()[:16],
            "licence": hashlib.sha256(licence_text.encode()).hexdigest()[:16], "source": source, "day": day}

today = record("example-8b", b"the weights", "Apache License 2.0 ...", "the maker's page", "2026-12-28")
print(json.dumps(today, indent=1))
later = record("example-8b", b"the weights", "New Community License ...", "the maker's page", "2027-06-01")
print("same file:", today["file"] == later["file"], "| same licence:", today["licence"] == later["licence"])
```

::: predict A model is called "Super-30B-free-finetune" on a download page, uploaded by a private person. The page says "Apache 2.0". Is that enough?
---
No. Nobody can give away more than they have. If it was made from a model with a restrictive licence, that licence still applies. Look for the "base model" on the page and read **its** licence. And a stranger's file has [other risks](@incidents) as well.
:::

::: exercise A start-up asks
"We offer a writing assistant to schools, 40,000 users, 1.5 million dollars revenue, and want to run Kimi K3.1 Pro on our own servers." Look at the table. What do you answer?
---
Probably allowed: it is far below the limits. But "model as a service" needs a definition: does a writing assistant count, or only selling direct access to the model? That must be read in the licence itself, and with growth, the limit of 20 million comes into view. A lawyer reads this for a day. And ask why it must be this one: a model under Apache 2.0 that passes the test saves the whole question. (This is not legal advice.)
:::

::: quiz What do you usually **not** get with "open weights"?
- [ ] The right to run the model
- [x] The data and the code it was made with
- [ ] The size of the model
---
You can use it and change it further, but not check what it was made from, and not build it again.
:::

::: recap
- Hosted, open weights, open source AI: three very different things.
- Apache and MIT are simple. Special licences aim at resellers and very large firms.
- Ask: may I, what must I do, can it end?
- Keep the licence text of the day together with the file.
:::
