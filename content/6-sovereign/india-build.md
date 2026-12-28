---
title: What India is building
lead: 45,000 GPUs, 15 released models, an hour of computing for less than half the market price. And an honest look at who gets it.
---
## The programme

The **IndiaAI Mission** has a budget of about 10,372 crore rupees. As of late 2026, from government sources:

- **More than 45,000 GPUs** available through private cloud companies. ([PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=2329978), 29 October 2026)
- About **111 million GPU hours** allocated to **237** approved users. 20 teams for own basic models selected, **15 models from 9 start-ups** published. ([PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2353332&reg=48&lang=2), December 2026) [[documented]]

The state does not own the GPUs. It pays part of the rent.

```sketch w=600 h=190 alt="The state gives a subsidy. Private cloud companies own the GPUs. Teams, start-ups and researchers rent them at a reduced price and publish models on the platform AIKosh."
box(14,60,110,56,'IndiaAI\nMission',{c:'own',fill:'own',tc:'ink',size:17}); arrow([128,76],[196,46],{c:'own'}); text(104,48,'subsidy',{size:15.5,c:'own'}); box(200,20,150,50,'private clouds',{c:'ref',fill:'ref',tc:'ink',size:17}); box(200,110,150,56,'start-ups,\nuniversities',{c:'heap',fill:'heap',tc:'ink',size:17}); arrow([128,100],[196,134],{label:''}); text(100,146,'approval',{size:15.5,c:'soft'}); arrow([275,74],[275,106],{both:true}); text(286,96,'GPU hours',{size:15,c:'soft'}); arrow([354,138],[426,138]); box(430,110,150,56,'models on\nAIKosh',{c:'ok',fill:'ok',tc:'ink',size:17})
```

## What does an hour cost?

The official price calculator, last changed on 14 November 2026, lists for on-demand use per GPU and hour, before tax: H100 **153 rupees**, H200 **140**, B200 **290.70**. A subsidy of up to 40% is possible with approval. ([Price calculator](https://compute.indiaai.gov.in/indiaaipricecalculator)) [[documented]]

```python run type
listed = {"H100": 153.0, "H200": 140.0, "B200": 290.70}
print("with the full subsidy of 40%:", {k: round(v * 0.6, 1) for k, v in listed.items()})
hours = 8 * 24 * 7                                     # 8 GPUs for one week
for name, price in [("portal, no subsidy", 153.0), ("portal, 40% subsidy", 153.0 * 0.6), ("market price E2E, 379", 379.0)]:
    print(f"{name:<24}{hours * price:>10,.0f} rupees for 8 H100 for a week")
```

You often read "65 rupees per hour". This number comes from an older official text. ([PIB note](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/feb/doc2026210784401.pdf), February 2026) It does not match today's prices of modern chips. It is probably an average over the whole stock, older chips included. That is my reading. [[assessed]] For your plan, use the calculator, not the headline.

## Who gets it?

The newspaper ThePrint evaluated all 304 approvals up to 8 October 2026: of 1,275 crore rupees of promised subsidy, **83%** went to nine builders of models. Researchers and students got **0.8%**. ([ThePrint](https://theprint.in/tech/indiaai-mission-9-model-builders-get-rs-1058-cr-of-govts-compute-subsidy-researchers-only-rs-10-cr/3076401/)) [[reported]] One can defend this: training is expensive. One can criticise it: ideas arise in many small places. In any case it is good to know before you write an application.

## The models

| Model | Size | Licence | Note |
|---|---|---|---|
| **Sarvam-105B** | 106 billion, of which 10.3 active | Apache 2.0 | 22 Indian languages ([card](https://huggingface.co/sarvamai/sarvam-105b)) |
| **Param2-17B** (BharatGen) | 17 billion, 2.4 active | Apache 2.0 | Hindi, English and 21 more languages ([card](https://aikosh.indiaai.gov.in/home/models/details/param2_17b_a2_4b_thinking.html)) |

[[documented]] Further ones on the platform AIKosh include EKA-1 (Soket), the Dhīr models (ZenteiQ) and Chariot-1 (Gan AI). I could not find a licence for these. Look at the page before you use one.

::: case Bhashini: small models, many people
The state's language service Bhashini covers 36 Indian languages in text and 23 in speech, with more than 350 models. Almost **24 million requests a day**, on **200 GPUs**. ([PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2353332&reg=48&lang=2), December 2026) [[documented]]
:::

::: hand How well are the 200 GPUs used?
24 million requests a day on 200 GPUs. How many per GPU and second on average? And if the peak is three times as high?
---
24,000,000 / 200 / 86,400 = **1.4 per second**, at the peak about **4**. This works because the models are small and special, not one giant for everything. A good example for the lesson on [model routing](@model-routing).
:::

## Chips

In July 2026, the government approved the second phase of its chip programme, with 1,27,500 crore rupees. ([PMIndia](https://www.pmindia.gov.in/en/news_updates/cabinet-approves-semicon-2-0-government-delivers-on-its-commitment-for-a-long-term-policy-support-to-semiconductors-in-india/)) [[documented]] An own AI chip within two years has been announced, but no technical data has been published. [[forecast]] Until then, the chips come from abroad.

::: predict Is Sarvam-105B a "sovereign" model?
---
It depends on the question. Trained in India, by an Indian company, with a licence that lets anyone go on using it: a strong yes for technology and law. On foreign chips: no at this layer. And **your** use of it by way of a foreign cloud would not be sovereign again. The word belongs to a **use**, not to a file.
:::

::: exercise Your application
You have an idea for a model for school books in Odia. What do you need before you apply for computing time?
---
A **test** that shows what is bad today (100 tasks, checked by teachers). Data with rights: who owns the books? A calculation of the hours: small attempt first, with an open basic model. And a comparison: is fine-tuning needed at all, or is [looking up](@tune-or-retrieve) enough? An application with these four points stands out.
:::

::: quiz Which price do you use for your plan?
- [ ] 65 rupees per hour, since it was in the news
- [x] The current price of the exact chip from the official calculator, without counting on a subsidy
- [ ] The dollar price of a US provider
---
Subsidies are approved individually. Plan without, and be glad if it comes.
:::

::: recap
- 45,000 GPUs at private clouds, the state subsidises.
- H100 at 153 rupees per hour before subsidy. Forget the 65.
- Most of the money goes to a few model builders.
- Open Indian models exist: check licence and quality with your own test.
:::
