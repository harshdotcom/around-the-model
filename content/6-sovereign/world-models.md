---
title: How other countries do it
lead: Switzerland gives away everything, even the recipe. Singapore builds on a Chinese model. Japan founds a company. Three ways to an own model, and what you can learn from them.
---
## Three meanings of "own model"

```sketch w=600 h=200 alt="Three ways: built completely from the beginning; a foreign basis with own languages on top; an own company with foreign chips."
[['from the\nground up','own data, own code,\neverything open','ok',14],['on a foreign\nbasis','foreign weights,\nown languages','own',212],['own company','own weights,\nforeign chips','ref',410]].forEach(([a,b,c,x])=>{box(x,24,176,70,a,{c,fill:c,tc:'ink',size:19}); text(x+88,122,b,{size:16.5,c:'soft',anchor:'middle'})}); text(14,186,'expensive',{size:16.5,c:'mut'}); text(212,186,'cheap, fast',{size:16.5,c:'ok'}); text(410,186,'expensive, a business',{size:16.5,c:'soft'})
```

| Country | Model | Way | Licence |
|---|---|---|---|
| **Switzerland** | Apertus 1.5 (July 2026), 8 and 70 billion | From the ground up, with open data and method | Apache 2.0 plus rules of use ([card](https://huggingface.co/swiss-ai/Apertus-v1.5-70B)) |
| **United Arab Emirates** | K2 Think V2 (January 2026), 70 billion | By its own account sovereign "from pre-training through post-training" | "Open source", licence not named ([MBZUAI](https://mbzuai.ac.ae/news/k2-think-v2-a-fully-sovereign-reasoning-model)) |
| **Singapore** | SEA-LION v4.5, 27 billion | On Alibaba's Qwen, with languages of South-East Asia | MIT ([card](https://huggingface.co/aisingapore/Qwen-SEA-LION-v4.5-27B-IT)) |
| **Saudi Arabia** | ALLaM, 7 billion | Focus on Arabic | Apache 2.0, by the card's header ([card](https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview)) |
| **France** | Mistral Large 4 (October 2026) | Company, own weights | Own licence: offering it to others as a service costs money ([report](https://www.i-scoop.eu/mistral-large-4-sovereign-ai/)) |
| **Japan** | Company of SoftBank, NEC, Honda and Sony, with state money | Being built up, no model yet | ([report](https://lilting.ch/en/articles/japan-ai-foundation-model-development-company)) |

[[documented]] for the first four, [[reported]] for France and Japan.

## What does each teach?

**Switzerland: openness as a goal.** With Apertus, one can find out what was in the training data. For authorities and research, this is worth more than two points in a ranking list.

**Singapore: do not be proud.** Why build a basis for hundreds of millions if a good one with a free licence exists? The country puts its money into what nobody else does: the languages of its region, and tests for them. The price: the basis comes from elsewhere, with everything that is in it.

**France: a business needs a licence.** Whoever only uses the model has it. Whoever wants to sell it as a service pays.

**Germany: ownership can change.** Aleph Alpha, long regarded as the German hope, agreed to merge with Canada's Cohere. In October 2026, the approval of the authorities was still pending. ([Report](https://www.eu-startups.com/2026/10/germanys-aleph-alpha-releases-kolibri-a-sovereign-ai-model-for-mission-critical-government-and-industry-applications/)) [[reported]] So a national champion is no guarantee. An **open licence on downloaded weights** is a better one.

## Which way for whom?

```python run type
def way(crore_rupees, months, good_basis_for_language, must_explain_training_data):
    if must_explain_training_data: return "take a fully open model (weights, code, data description) and adapt it"
    if good_basis_for_language: return "take the basis as it is, and build test and search for your subject"
    if crore_rupees < 50 or months < 12: return "adapt an open basis to the language, and publish the test"
    return "own model, but only together with others"

for who, x in {"district administration": (1, 4, True, False), "university for a small language": (3, 10, False, False),
               "data protection authority": (5, 12, True, True), "consortium of states": (900, 30, False, False)}.items():
    print(f"{who:<33}{way(*x)}")
```

::: predict Suppose that next year a better open basis appears, from another maker. What must Singapore own to be able to change quickly?
---
What remains: the **data** for its languages, the **tests**, the way of adapting, and the people. The basis is exchangeable, and gets better every few months by itself. That is a clever division: own what lasts, borrow what becomes old quickly.
:::

::: exercise Your country, your language
For a language that you speak: which two open models would you compare, and with which 20 tasks?
---
For Hindi, for example: an Indian one (Sarvam or Param2) and an international one with a similar size. Tasks from life, not translated from English: understanding a form, an idiom, a mixture of Hindi and English as in chats, numbers in lakh and crore, a polite and a familiar letter. Let two people evaluate, without knowing which model it was.
:::

::: quiz What is the advantage of building on a foreign open basis?
- [ ] One is completely independent
- [x] Little money goes a long way, because only what is missing has to be built
- [ ] The data of the basis is known
---
In exchange, you inherit what is in the basis, good and bad.
:::

::: recap
- Three ways: from the ground up, on a foreign basis, own company.
- Switzerland: openness. Singapore: own what lasts.
- National champions can be sold, downloaded weights cannot.
- Data, tests and people are the lasting property.
:::
