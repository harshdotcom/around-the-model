---
title: What a call costs
lead: Four numbers, one multiplication each. After this lesson no bill for AI should surprise you.
---
## The four numbers

A hosted model is paid by the token. The price list has different prices for:

1. **Input**: what the model reads.
2. **Cached input**: what it read before in exactly the same form at the start of the text. Much cheaper.
3. **Output**: what it writes, including its hidden thinking.
4. **Batch**: the same work without hurry, often at half the price.

::: hand One support answer
Prices per million tokens: input 2.00, cached input 0.20, output 10.00. The request has 6,000 input tokens, of which 5,000 are the fixed rules and come from the cache. The answer has 300 tokens. What does it cost, and what do 50,000 answers a month cost?
---
Fresh input: 1,000 × 2.00 / 1,000,000 = 0.0020. Cached: 5,000 × 0.20 / 1,000,000 = 0.0010. Output: 300 × 10.00 / 1,000,000 = 0.0030. Together **0.0060**. Times 50,000 = **300** a month.
:::

```python run type
def cost(tokens_in, cached, tokens_out, price_in, price_cached, price_out):
    fresh = tokens_in - cached
    return (fresh * price_in + cached * price_cached + tokens_out * price_out) / 1_000_000

plan = dict(price_in=2.00, price_cached=0.20, price_out=10.00)
print("with cache:   ", f"{cost(6000, 5000, 300, **plan) * 50_000:8.2f} a month")
print("without cache:", f"{cost(6000, 0, 300, **plan) * 50_000:8.2f} a month")
print("long answers: ", f"{cost(6000, 5000, 1500, **plan) * 50_000:8.2f} a month")
```

Three changes to the same service, three very different bills. Before anybody discusses a cheaper model, look at these.

## Real price lists, December 2026

Prices in dollars per million tokens, read on 27 December 2026. They change often, so open the link before you use them.

| Model | Input | Cached | Output |
|---|---|---|---|
| [GPT-6.2 Sol](https://developers.openai.com/api/docs/pricing?lang=en) (OpenAI, middle) | 2.00 | 0.10 | 10.00 |
| [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) (OpenAI, small) | 0.10 | 0.01 | 0.50 |
| [Claude Sonnet 5.6](https://platform.claude.com/docs/en/about-claude/pricing?hsLang=en) (Anthropic, middle) | 2.00 | 0.10 | 10.00 |
| [Claude Haiku 5.5](https://platform.claude.com/docs/en/about-claude/pricing?hsLang=en) (Anthropic, small) | 0.10 | 0.01 | 0.50 |
| [Mistral Large 4](https://docs.mistral.ai/inference/pricing) (Mistral) | 0.70 | 0.07 | 2.10 |
| [DeepSeek V4.1 Flash](https://api-docs.deepseek.com/quick_start/pricing), off-peak | 0.15 | 0.003 | 0.60 |

The [numbers sheet](@numbers) has more. Look at the pattern instead of the names: output costs mostly three to five times as much as input, cached input a small fraction, and the small model of a family is about twenty times cheaper than the middle one.

::: trap Small print that changes the sum
- Writing into the cache can cost **more** than normal input, for example 1.25 times at Anthropic for five minutes. It pays off from the second use.
- Very long requests can cost double, small models have limits after which another price applies.
- Some prices depend on the hour. DeepSeek charges twice as much at peak times, which in India are 06:30 to 09:30 and 11:30 to 15:30 on weekdays.
:::

## The number that matters

Price per token is what the vendor sells. You need **cost per finished task**.

::: predict Model A costs 0.01 per try and solves the task in 50% of the tries. Model B costs 0.015 and solves 95%. A failed try costs a person two minutes, worth 0.50. Which is cheaper per finished task?
---
Let every failure be repaired by the person. A: 0.01 + 0.5 × 0.50 = **0.26**. B: 0.015 + 0.05 × 0.50 = **0.04**. The "expensive" model costs a sixth. The person's time, not the token, is the largest number in the sum.
:::

```python run
def per_finished_task(price_per_try, success, cost_of_failure):
    return price_per_try + (1 - success) * cost_of_failure

for name, price, ok in [("A, cheap", 0.010, 0.50), ("B, dear", 0.015, 0.95)]:
    print(f"{name:<9} {per_finished_task(price, ok, 0.50):.3f}")
```

::: exercise Your own estimate
Take any AI feature you would like to build. Guess the four token numbers and the requests per day. Compute one month with a middle and a small model from the table.
---
Example: 2,000 questions a day, 4,000 tokens in (3,000 cached), 250 out. Middle model at 2.00 / 0.10 / 10.00: (1,000 × 2 + 3,000 × 0.10 + 250 × 10) / 1,000,000 = 0.0048 per question, × 60,000 = **288 dollars** a month. Small model at 0.10 / 0.01 / 0.50: (100 + 30 + 125) / 1,000,000 = 0.000255, × 60,000 = **15.30 dollars**. The factor is about 19. Whether the small one is good enough is a question for [a test](@evals).
:::

::: quiz A team wants to cut its bill in half. What should it look at first?
- [ ] A cheaper vendor
- [x] Which part of the bill is fresh input, cached input and output
- [ ] Shorter questions from the users
---
You cannot reduce what you have not split. In agents, the largest part is often input that is read again and again.
:::

::: recap
- Input, cached input, output and batch have different prices.
- The bill is a sum of three multiplications. Do it before you build.
- A stable beginning of the prompt is the cheapest saving there is.
- Count cost per finished task, with the price of failure in it.
:::
