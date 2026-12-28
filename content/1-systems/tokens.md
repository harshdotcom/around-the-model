---
title: Tokens, the unit of everything
lead: A model does not read letters or words. It reads tokens. Speed, price and memory are all counted in them, so we start here.
---
## A sentence, cut into pieces

Computers need numbers. So before a model reads your text, a small program called the **tokenizer** cuts it into pieces and replaces each piece by its number from a fixed list. The pieces are **tokens**.

```sketch w=600 h=190 alt="The text unbelievable books is cut into un, believ, able, books, and each piece gets a number."
text(12,40,'unbelievable books',{size:26}); arrow([260,34],[316,34]); text(324,40,'tokenizer',{size:20,c:'ref'});
cells(20,80,['un','believ','able',' books'],{cw:100,h:42,c:'heap',size:18}); cells(20,140,['403','8291','481','3120'],{cw:100,h:36,c:'own',size:17}); text(440,108,'tokens',{size:19,c:'heap'}); text(440,164,'their numbers',{size:19,c:'own'})
```

Common words are one token. Rare words, names and long numbers fall into several. The numbers in this drawing are invented. Every model family has its own list.

## Make your own tokenizer

The usual method is called **byte pair encoding**. Start with single letters. Find the pair of neighbours that appears most often and glue it together. Repeat.

```python run type
from collections import Counter

words = ["low", "lower", "lowest", "newer", "newest", "low"]
text = [list(w) for w in words]

for step in range(5):
    pairs = Counter((w[i], w[i + 1]) for w in text for i in range(len(w) - 1))
    a, b = max(pairs, key=lambda p: (pairs[p], p))
    for w in text:
        i = 0
        while i < len(w) - 1:
            if (w[i], w[i + 1]) == (a, b):
                w[i:i + 2] = [a + b]
            i += 1
    print(f"glue {a!r} + {b!r}:", text[2], text[4])
```

After five steps "west" is one piece in both words, although nobody told the program about word endings. It only counted. A real tokenizer does this about a hundred thousand times over a huge amount of text.

::: predict The list was learned mostly from English text. What happens to a Hindi sentence?
---
Its pieces were seen less often, so fewer of them were glued. The same meaning needs **more tokens**. It costs more, takes longer and fills the context sooner. How much more depends on the tokenizer. Part 6 has [a whole lesson](@languages) about it, because it matters a great deal in India.
:::

## Rules of thumb

- In English, 100 tokens are roughly 55 to 75 words, depending on the tokenizer.
- Code, numbers and other languages need more tokens per word.
- The same text gives different counts with different models. Anthropic says that its tokenizer since Opus 4.7 makes about 30% more tokens for the same text than the one before. ([Pricing page](https://platform.claude.com/docs/en/about-claude/pricing?hsLang=en)) [[documented]]

So a price "per million tokens" cannot be compared between two vendors without counting **your** text with both tokenizers.

::: hand A price that is not what it seems
Model A costs 2.00 per million tokens and turns your document into 10,000 tokens. Model B costs 1.70 and turns it into 13,000. Which is cheaper for this document?
---
A: 10,000 × 2.00 / 1,000,000 = **0.0200**. B: 13,000 × 1.70 / 1,000,000 = **0.0221**. A is cheaper, although its price per token is higher.
:::

::: exercise Letters in a word
People like to laugh because models sometimes miscount the letters in a word. Explain why, in one sentence, using this lesson.
---
The model never sees the letters. It sees one or two numbers that stand for the whole word, and it has to remember how that piece is spelled.
:::

::: quiz What decides how many tokens a text has?
- [ ] The number of letters
- [x] The tokenizer of the model you send it to
- [ ] The length of the answer
---
Every vendor offers a way to count tokens before you send. Use it instead of guessing.
:::

::: recap
- Text is cut into tokens, and each token is a number from a fixed list.
- Frequent pieces are glued together, rare ones are not.
- Price, speed and memory are counted in tokens.
- Compare the cost of your text, not the price per token.
:::
