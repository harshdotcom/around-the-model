---
title: Reading the offers
lead: Every large provider now sells "sovereign AI". Behind it are five different things. With one page of questions, you find out which.
---
## Five things that are called the same

```sketch w=600 h=230 alt="Five offers from left to right with growing control: processing in the region, own organisation of the provider in the country, local partner runs foreign technology, technology in your own cellar, open model with your own people."
[['region','processed in\nthe country','soft'],['own branch','provider, but\nseparate firm','own'],['partner','local firm runs\nforeign technology','own'],['in your cellar','foreign box,\nno cable','ref'],['open model','your people','ok']].forEach(([a,b,c],i)=>{box(10+i*118,150-i*30,108,50+i*30,a,{c,fill:c=='soft'?undefined:c,tc:'ink',size:16}); text(64+i*118,218,'',{size:12}); text(64+i*118,136-i*30-(b.includes('\n')?14:0),b,{size:13.5,c:'soft',anchor:'middle'})}); text(12,222,'more control, more own work',{size:16.5,c:'soft'}); arrow([262,217],[580,217],{c:'soft'})
```

1. **Region**: the provider computes in your country. (AWS, OpenAI, Google, Microsoft in India)
2. **Own branch**: a separate firm of the provider under local law, with local staff. Example: the AWS European Sovereign Cloud, since January 2026. ([AWS](https://aws.amazon.com/blogs/aws/opening-the-aws-european-sovereign-cloud)) [[documented]]
3. **Partner**: a local firm runs the foreign technology. Example: S3NS, see [Degrees](@degrees).
4. **In your cellar**: foreign software and hardware, on your premises, even without a cable. Example: Microsoft's Sovereign Private Cloud, which can be operated completely disconnected. ([Microsoft](https://blogs.microsoft.com/blog/2026/02/24/microsoft-sovereign-cloud-adds-governance-productivity-and-support-for-large-ai-models-securely-running-even-when-completely-disconnected/)) [[documented]]
5. **Open model** with your own people or a national provider.

## India: the exact state

"Available in India" is true for some models and not for others. As of **27 December 2026**: [[documented]]

| Offer | Processed in India | Source |
|---|---|---|
| Claude directly from Anthropic | **No**. Choice only "global" or "USA" | [Docs](https://platform.claude.com/docs/en/manage-claude/data-residency.md) |
| Claude through Amazon Bedrock | Yes, **certain** models (Opus 5, Sonnet 5, Haiku 4.5), between Mumbai and Hyderabad | [AWS](https://aws.amazon.com/blogs/machine-learning/amazon-bedrock-expands-claude-model-availability-to-india-cross-region-inference/) |
| OpenAI directly | Only **one** model (`gpt-6-luna`). Storage in India for more | [Docs](https://developers.openai.com/api/docs/guides/data-residency.md) |
| OpenAI through Bedrock | GPT-5.6 Terra and Luna | [AWS](https://aws.amazon.com/about-aws/whats-new/2026/08/amazon-bedrock-openai-india-v1/) |

So ask for the **exact model name**, not for the provider. The newest models usually come last. And price: OpenAI's regional endpoints cost 10% more.

## Confidential computing

What remains is a question: can the operator of the data centre read my data while it is being computed? Normally yes, in memory. **Confidential computing** lets the chip encrypt the memory and prove what is running (**attestation**). In October 2026, NVIDIA described it for its newest systems as well. ([NVIDIA](https://blogs.nvidia.com/blog/confidential-computing-model-builders-infra/)) [[documented]]

```python run type
import hashlib, hmac
CHIP = b"burnt into the chip at the factory"                       # in reality: a pair of keys with a certificate of the maker
def report(program, nonce): m = hashlib.sha256(program).hexdigest(); return m, hmac.new(CHIP, (m + nonce).encode(), hashlib.sha256).hexdigest()

expected = hashlib.sha256(b"model server v4").hexdigest()
def send_secret(program, nonce="fresh-5531"):
    measured, seal = report(program, nonce)                        # the chip says what is REALLY running
    if not hmac.compare_digest(seal, hmac.new(CHIP, (measured + nonce).encode(), hashlib.sha256).hexdigest()): return "report is forged"
    return "key is handed over" if measured == expected else "NO key: a different program is running there"

print(send_secret(b"model server v4")); print(send_secret(b"model server v4 + copies everything"))
```

It protects against a curious **operator**. It does not protect against: faults in the program itself, the maker of the chip, a stop of supplies, or an order to the one who holds the **key**.

## The page of questions

1. Exactly which models, processed where? Also at peak load?
2. Which company operates it, with a seat where, owned by whom?
3. Who can get access as an administrator, and do I see it in a log?
4. Which data is stored, where, for how long? Bills, misuse checks and support too?
5. Who holds the keys?
6. Does it go on if the cable abroad is cut? For how long?
7. What do I get at the end: data in which format, within how many days?
8. What does it cost **more** than the ordinary offer, and what functions are missing?

::: predict An offer says "sovereign", but in question 6 the answer is: "The licence server in the USA is asked every 72 hours." What do you make of it?
---
After three days without contact, everything stands still. It is a rented service with local furniture. That may be all right for your purpose. But it is step 1 or 2 on the [ladder](@degrees), not 3. Precisely such small sentences decide.
:::

::: exercise Practise
Find the page on data residency of a provider you use. Answer questions 1, 4 and 8 from it. How long did it take?
---
If you find the answer within 10 minutes, this is a good sign for the provider. If the answers are spread over five pages with different dates, write to them and ask for one binding answer. Keep it.
:::

::: quiz "Our AI is available in the Mumbai region." What do you ask first?
- [ ] How fast is it?
- [x] Exactly which models are processed there?
- [ ] Who built the data centre?
---
At launch, it is often two or three models, not the whole range.
:::

::: recap
- Five offers: region, branch, partner, cellar, open model.
- Ask about the exact model and all logs.
- Confidential computing protects against the operator, not against everything.
- Eight questions, in writing.
:::
