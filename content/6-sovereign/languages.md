---
title: Languages, and what they cost
lead: The same sentence in Hindi once cost four and a half times as much as in English. With a newer list of tokens, it is a third more. This difference decides whether AI becomes affordable in a village.
---
## A measurement

A model reads [tokens](@tokens). The list of tokens is learned from texts. If there was little Hindi in them, Hindi words are cut into tiny pieces.

We take one sentence, "Your order will arrive on Monday. If the book is damaged, you can return it within thirty days.", and three translations. I counted with the two public token lists of OpenAI (`cl100k`, 2023, and `o200k`, 2024) on 28 December 2026, with the package `gpt-tokenizer`:

| | Characters | Older list | Newer list |
|---|---|---|---|
| English | 95 | 21 | 21 |
| Hindi | 92 | **95** | **28** |
| Tamil | 112 | **149** | **37** |
| Hindi in Latin letters | 106 | 39 | 34 |

It is one single sentence, so not a statistic. But the direction is clear, and you can repeat it with your own sentences.

```sketch w=600 h=190 alt="Bars: English 21, Hindi 95 with the old list and 28 with the new one, Tamil 149 and 37."
bars(10,8,[['English',21,'21','ref'],['Hindi, 2023',95,'95','mut'],['Hindi, 2024',28,'28','ok'],['Tamil, 2023',149,'149','mut'],['Tamil, 2024',37,'37','ok']],{lw:130,rh:35})
```

## Why does it happen?

Computers store a Latin letter in one byte, a Devanagari character in **three**. A list that hardly knows Hindi falls back to bytes.

```python run type
for word in ["order", "ऑर्डर", "किताब", "புத்தகம்"]:
    b = word.encode("utf-8")
    print(f"{word:<10} {len(word)} characters, {len(b):>2} bytes: {b[:6].hex(' ')} ...")

english, factors = 21, {"English": 21, "Hindi, older list": 95, "Hindi, newer list": 28, "Tamil, older list": 149, "Tamil, newer list": 37}
print("\n100,000 conversations a month with 1,500 English tokens each, 2 dollars per million:")
for name, n in factors.items():
    tokens = 1_500 * n / english
    print(f"  {name:<20}{100_000 * tokens * 2 / 1e6:>7,.0f} dollars, and 32,000 tokens of context hold only {32_000 / tokens:>4.0f} such conversations")
```

It is not only the money. More tokens also mean: longer [waiting](@latency), a sooner full [context](@context-window), and often weaker answers, because the model has seen the pieces less often.

## Quality is not in the number

"Supports 22 languages" can mean: has been tested in 22, or has seen a few texts in 22. Test yourself, with people who speak the language **at home**. What automatic comparisons overlook:

- **Mixture**: "Mera order abhi tak nahi aaya, please check". This is how people really write.
- **Script**: the same language in Devanagari and in Latin letters. Is the answer in the script of the question?
- **Politeness**: आप, तुम or तू. The wrong one is an insult.
- **Numbers**: 1,20,000 and lakh, not 120,000.
- **Spoken language**: dialects, noise, words from three languages in one sentence.
- **Translated thinking**: answers that are correct but sound like a translated American manual.

```python run type
import re
def script(text):
    count = {"Devanagari": len(re.findall(r"[\u0900-\u097f]", text)), "Tamil": len(re.findall(r"[\u0b80-\u0bff]", text)), "Latin": len(re.findall(r"[a-zA-Z]", text))}
    return max(count, key=count.get)
def lakh(n):
    s = str(n); head, tail = s[:-3], s[-3:]
    return (re.sub(r"(?<=\d)(?=(\d\d)+$)", ",", head) + "," + tail) if head else tail

for q, a in [("मेरा ऑर्डर कहाँ है?", "Your order is on the way."), ("Mera order kahan hai?", "Aapka order raaste mein hai.")]:
    print(script(q), "->", script(a), "ok" if script(q) == script(a) else "WRONG SCRIPT")
print([lakh(n) for n in (950, 120000, 10372000000)])
```

Two checks in ordinary code, for every answer. They catch the most embarrassing mistakes.

## Four ways to get better

1. **Choose** a model with a suitable token list. Measure 100 of your own sentences.
2. **Search** in the language of the documents, answer in the language of the user. ([Hybrid search](@hybrid-search))
3. **Special small models** for hearing and speaking, as [Bhashini](@india-build) does.
4. **Adapt** an open model, if you have tens of thousands of good examples. ([Tune or retrieve](@tune-or-retrieve))

::: predict Is it a good idea to translate every question into English, answer it, and translate it back?
---
Sometimes: for factual questions with a weak model, it can be better. The price: two more calls, more waiting time, and loss at each border, of politeness, proper names and special terms ("7/12 extract" from the land register becomes nonsense). Test both ways with the same 50 tasks. The better the models become, the more rarely the detour pays.
:::

::: exercise Your price factor
Take ten real sentences in your language and their English translations. Count the tokens with your provider's counting function. What is your factor?
---
Under 1.5 is good. Above 2.5, it is worth looking for another model, since everything becomes 2.5 times as expensive and slower. Repeat this with every new model: this number changes the most between two generations.
:::

::: quiz Why did the Hindi sentence cost so many tokens with the older list?
- [ ] Because Hindi sentences are longer
- [x] Because the list hardly contained Hindi pieces, so the text was cut almost into bytes
- [ ] Because the model translates internally
---
With 92 characters, the sentence is even shorter than the English one.
:::

::: recap
- Tokens per sentence differ greatly by language and list. Measure.
- More tokens: more expensive, slower, less room.
- Test mixture, script, politeness, numbers with real people.
- Small checks in code catch gross mistakes.
:::
