---
title: A model on your own computer
lead: Enough paper. In a quarter of an hour, a real language model answers on your Mac, without an account and without the internet.
---
> The commands in this lesson were **not run** on this site's test machine: it could not reach the download servers. They come from the makers' documentation, read on 28 December 2026.

## First the sum

How much memory does your Mac have? Apple menu, "About This Mac". Leave at least 4 GB for the system, better 6.

| Memory | Try, for example |
|---|---|
| 8 GB | A model with 2 to 4 billion parameters at 4 bits (2 to 3 GB) |
| 16 GB | 4 to 12 billion (3 to 8 GB) |
| 32 GB | 26 to 35 billion as a [mixture of experts](@experts) (16 to 20 GB) |

```python run type
def fits(mac_gb, model_gb, context_gb=1.5, system_gb=4):
    left = mac_gb - system_gb - model_gb - context_gb
    return "comfortable" if left > 2 else "tight" if left >= 0 else "no"

for mac in [8, 16, 32]:
    print(f"{mac} GB Mac:", {size: fits(mac, size) for size in [2.5, 4.6, 8, 18]})
```

## Way one: Ollama

[Ollama](https://ollama.com) is the simplest way. Install it from its page, then:

```sh plain
$ ollama run gemma4:e2b
```

It downloads the model (several gigabytes) and starts a conversation. Gemma 4 is an open model by Google under the Apache 2.0 licence. The [list of versions](https://ollama.com/library/gemma4) shows sizes from 4.6 GB upwards. If that is too much for your Mac, choose a smaller one there.

Ollama is also a **server** on your computer, and it understands the same message format as our stand-in. So your program from the [setup](@setup) can talk to it, without a changed line:

```sh plain
$ export MODEL_URL=http://localhost:11434/v1
$ export MODEL_NAME=gemma4:e2b
$ python3 ask.py
```

## Way two: llama.cpp

[llama.cpp](https://github.com/ggml-org/llama.cpp) is the engine many others build on. It gives you more control and shows you more of what is happening.

```sh plain
$ llama cli -hf ggml-org/Qwen3.5-0.8B-GGUF          # talk in the terminal
$ llama serve -hf ggml-org/Qwen3.5-0.8B-GGUF        # a server for programs
```

This tiny model (0.8 billion) runs on nearly everything. It is quick, and often wrong. That makes it an excellent teacher.

## Five experiments

1. **Speed.** Ollama shows it with `ollama run gemma4:e2b --verbose`. Compare it with the [limit](@speed-limit): bandwidth of your chip divided by the file size.
2. **A long input.** Paste ten pages and wait for the first word. That is prefill.
3. **The same question three times.** Are the answers the same? ([Sampling](@sampling))
4. **Hindi and English.** Ask the same thing in both. Which is slower, and which is better? ([Languages](@languages))
5. **Ask about something it cannot know**, such as your street. Does it admit it?

Write down the numbers. From now on you have a real machine with which you can check every claim of this course.

::: predict Your Mac has 16 GB, the model 8 GB. You open a browser with 40 tabs, and the model becomes ten times slower. Why?
---
The memory is shared. If it no longer fits, the system moves parts to the disk, and every token has to fetch them again. A disk is a hundred times slower than memory. The [pipe](@speed-limit) has become a straw.
:::

::: trap Where do the files come from?
Anyone can upload a "model". Take them from the maker or from the lists of these programs. Formats such as GGUF and safetensors contain only numbers and text. Older files ending in `.bin`, `.pt` or `.pkl` can contain a **program** that runs when they are loaded. Do not open those from strangers.
:::

::: exercise Is it enough for you?
Take five real tasks from your week and give them to the local model and to a large hosted one. In which does the small one keep up?
---
Usually: shortening, reformulating, sorting, extracting fields from short texts, simple programs. Usually not: long chains of thought, rare knowledge, large programs. That is your personal map for [choosing the right size](@model-routing).
:::

::: quiz Why can `ask.py` talk to the stand-in and to Ollama without a change?
- [ ] Both run on the same computer
- [x] Both understand the same message format, and only the address differs
- [ ] Ollama contains the stand-in
---
This is worth a lot in your own systems: the model behind the address can be replaced.
:::

::: recap
- First compute whether it fits, then download.
- Ollama for simplicity, llama.cpp for control.
- Both are servers with the usual message format.
- Measure the speed and compare it with the limit.
:::
