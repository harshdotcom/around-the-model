---
title: Pin everything down
lead: "It was better on Tuesday." If you can bring back Tuesday, this sentence is a task of five minutes. If not, it is a mystery for ever.
---
## What makes up a version

A **manifest** is a small file that lists every part that influences the behaviour, each with a fixed version or a fingerprint.

```python run type file=manifest.py
import hashlib, json

def mark(text):
    return hashlib.sha256(text.encode()).hexdigest()[:10]

prompt = "You are the helper of Kaveri Books. Answer only from the given facts."
tools = json.dumps([{"name": "find_order", "needs": ["number"]}], sort_keys=True)

release = {
    "code": "commit 4f1c2ab",
    "model": "granite-4.1-8b", "weights": "sha256:9b7e...", "bits": 8,
    "server": "vllm 0.36.0",
    "settings": {"max_tokens": 600, "temperature": 0.2},
    "prompt": mark(prompt), "tools": mark(tools),
    "documents": "index of 2026-12-27", "embedding": "qwen3-embedding-0.6b",
    "eval": "tasks-v14: 47 of 50",
}
release["id"] = mark(json.dumps(release, sort_keys=True))
print("release", release["id"])

changed = dict(release, prompt=mark(prompt + " Be brief.")); changed.pop("id")
print("release", mark(json.dumps(changed, sort_keys=True)), "after two more words in the prompt")
```

Two words, another release. This is not pedantry. Two words have changed the behaviour of large products.

::: case Twenty-five words
In April 2026, Anthropic explained in public why its programming agent had become worse for some weeks. Three small changes **around** the model were the cause: a lower default effort, a bug that deleted old thoughts, and a line in the prompt that limited texts between tool calls to 25 words. The model itself was unchanged. ([Anthropic](https://www.anthropic.com/research/april-23-postmortem)) [[documented]]
:::

## Names that lie

- `latest` and `stable` point to something different tomorrow. Use the full version.
- Hosted models usually have a name with a fixed version and one that moves along. Take the fixed one, and write the **end date** of the version into the calendar.
- An open model on a download page can be replaced by its owner under the same name. Only the fingerprint of the file proves which one you have.

## Where the prompt lives

In the same place as the code: under version control, with a reason for each change, checked by a second person. Not in a web form where somebody quickly improves a sentence in the evening.

::: predict The marketing department wants to change the greeting without waiting for the developers. How can that work, without giving up the rule?
---
They may edit the text in a simple form, and saving creates a **suggested** new release. The tests run automatically. If they pass, somebody presses "release". It takes five minutes instead of a week, and everything is written down.
:::

## Conversations that outlive a release

A conversation started with release 14 and continues tomorrow with release 15. For a chat, this hardly matters. For an agent that works for three days, it does: its notes and tool calls were made for the old tools. Note in each run with which release it **began**, and let it finish with it if possible. ([Deploying agents](@agent-deploy))

::: exercise Find the difference
Release 31 answers worse than 30. The manifests differ in three places: server version, one tool description, state of the documents. How do you find the culprit?
---
Change back one at a time and run the tasks: 31 with the old documents, 31 with the old tool description, 31 with the old server. At most three runs. This is only possible because the manifests exist. And next time, change only one thing per release.
:::

::: quiz What is the best proof that a downloaded model file is the one you tested?
- [ ] Its name
- [ ] Its size
- [x] Its fingerprint (hash)
---
Name and size can be the same for different contents.
:::

::: recap
- A manifest lists code, model, bits, server, settings, prompt, tools, documents.
- Every change makes a new release number.
- No names that move.
- Prompts are code. Treat them like that.
:::
