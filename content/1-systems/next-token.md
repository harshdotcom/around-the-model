---
title: One token at a time
lead: A language model does one thing. It looks at the tokens so far and gives every possible next token a score. Everything else is built from repeating that.
---
## Guess the next word

"The train leaves at ..." You already have a few candidates in your head, some more likely than others. A model does the same with numbers: for each token in its list it gives a **probability**.

```sketch w=600 h=200 alt="The words The train leaves at go into the model. Out come bars: nine 0.31, six 0.24, noon 0.12, banana 0.0001."
box(8,70,176,50,'The train leaves at',{c:'soft',tc:'ink',size:17}); arrow([186,95],[222,95]); box(226,60,90,70,'model',{c:'heap',fill:'heap',tc:'ink'}); arrow([320,95],[350,95]); bars(340,24,[['nine',31,'31%','heap'],['six',24,'24%','heap'],['noon',12,'12%','heap'],['banana',.3,'0.01%','dim']],{lw:80,bw:110,rh:38})
```

Then one token is picked, glued to the end, and the whole thing starts again with a text that is one token longer. This is called **autoregressive** generation: the model reads its own output.

## A model you can read in full

This toy learns from four sentences which word followed which. It is a real language model, only a very poor one: it looks back a single word.

```python run type toy
from collections import Counter, defaultdict

learn = """the train leaves at nine . the train is late .
the bus leaves at six . the bus is late ."""

after = defaultdict(Counter)
words = learn.split()
for a, b in zip(words, words[1:]):
    after[a][b] += 1

def next_word(word):
    counts = after[word]
    total = sum(counts.values())
    return {w: round(n / total, 2) for w, n in counts.most_common()}

print("after 'the':", next_word("the"))
print("after 'at': ", next_word("at"))

text = ["the"]
while text[-1] != "." and len(text) < 10:
    text.append(max(next_word(text[-1]), key=next_word(text[-1]).get))
print(" ".join(text))
```

::: predict Ask this toy for the word after "leaves at". Can it know whether the sentence was about the train or the bus?
---
No. It sees only the last word, "at". A real model looks back over the whole text. How it does that is the next lesson.
:::

## What follows from this for a system

Four facts of engineering come straight from "one token at a time":

1. **Long answers take long.** Each token needs one more run through the model. Twice the length, twice the time.
2. **Output costs more than input.** Reading can be done many tokens at once. Writing cannot.
3. **The model cannot take back a word.** If the first sentence is wrong, the rest is built on it. That is why letting a model think before it answers helps.
4. **It always answers.** There is always a most likely next token, also when the model knows nothing. A fluent answer is not evidence.

::: idea Fluent is not true
The model was trained to continue text in a likely way. Often the likely way is also the true one. When it is not, the text looks exactly the same. This is called a **hallucination**. So the check has to come from **outside** the model. You will meet this sentence again in every part.
:::

::: exercise Give it a better memory
Change the toy so that it looks at the last **two** words. Which question can it answer now that it could not before? What gets worse?
---
Use `after[(a, b)][c]` with three neighbours at a time. Now "train leaves at" and "bus leaves at" still both end in "leaves at", so two words are not enough here either. You need three. And with every word of memory, most combinations were never seen, so the toy more often has no answer at all. Counting does not scale. That is why real models **compute** the probabilities instead of looking them up.
:::

::: quiz Why does an answer of 1,000 tokens take about ten times as long as one of 100?
- [ ] The model checks long answers more carefully
- [x] Every token needs its own run through the model
- [ ] Long answers are sent over the network in pieces
---
This is the most useful single fact about the speed of language models. The next lessons make it precise.
:::

::: recap
- A model gives a probability to every possible next token.
- One is picked and added, and the model runs again.
- Writing is slow because it goes token by token.
- There is always a next token, so there is always an answer, right or wrong.
:::
