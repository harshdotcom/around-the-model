---
title: Notice when it gets worse
lead: Ordinary programs break with a bang. AI systems get worse quietly, in a friendly tone. Four instruments make it audible.
---
## Why it gets worse without any change

- **The world changes**: a new product, a new law, a festival. The questions are different from those in your test.
- **The documents change**: someone uploads a draft with old prices.
- **The model changes**, if you did not [pin it](@versions).
- **The users change**: they learn what works, or somebody shares a trick.

This slow movement is called **drift**.

## Four instruments

```sketch w=600 h=190 alt="Four gauges: alive, fast and cheap, good, and same as before."
[['alive?','errors,\nqueue','mut'],['fast, cheap?','p95, cost\nper task','own'],['good?','sample,\nmarked daily','ok'],['like before?','length, topics,\nrefusals','ref']].forEach(([a,b,c],i)=>{shape('ellipse',[76+i*149,66,118,92],{c,fill:c}); text(76+i*149,72,a,{size:17,anchor:'middle'}); text(76+i*149,140,b,{size:16,anchor:'middle',c:'soft'})})
```

1. **Alive?** Errors, queue, timeouts. Classical alarms, day and night.
2. **Fast and cheap?** p95 and cost per finished task. Cost needs a hard limit, not only an alarm.
3. **Good?** Every day, take 50 random real conversations and have them marked, by a [judge](@judges) that has passed its exam, and 5 of them by a person.
4. **Like before?** Simple counts whose jump shows that **something** has changed: length of answers, share of "I do not know", languages, topics.

The fourth one is cheap and surprisingly good. You do not need to know what is wrong to see that something is different.

```python run type
import math, random
random.seed(8)

def jump(before, today, limit=4.0):
    mean = sum(before) / len(before)
    spread = math.sqrt(sum((x - mean) ** 2 for x in before) / (len(before) - 1))
    how_far = (today - mean) / spread
    return f"{today:5.1f} (usually {mean:.1f}) {'<-- LOOK' if abs(how_far) > limit else 'ok'}"

lengths = [random.gauss(142, 5) for _ in range(21)]          # average answer length, last three weeks
refused = [random.gauss(3.1, 0.4) for _ in range(21)]        # percent "I could not find that"
print("answer length ", jump(lengths, 146))
print("not found, %  ", jump(refused, 9.8))
```

"Not found" has tripled. Nobody complained, because the answer is polite. Probably the search index was not updated last night.

::: predict Which alarm would you prefer: one that rings 30 times a week, mostly for nothing, or one that rings once a month and is always right, but misses some things?
---
The second for everything that wakes people at night. After three weeks, nobody reads the first any more, not even when it is right. The first can go into a report that somebody looks at in the morning.
:::

## An alarm needs an answer

For every alarm, write down beforehand: What does it mean? Who looks at it? What is the first step? Without these three lines, delete the alarm.

::: exercise The strange Thursday
On Thursday, the cost per conversation rises from 0.4 to 1.9 cents. Errors, speed and complaints are as usual. Where do you look?
---
Tokens in, from the cache, and out, compared with Wednesday. Suspicion 1: the share from the [cache](@caching) has fallen to zero, because something now changes at the beginning of the prompt. Suspicion 2: a tool returns gigantic results. Suspicion 3: a single customer sends huge texts. The [trace](@observability) with its fields answers this in minutes.
:::

::: quiz Your quality alarm is based on thumbs up and thumbs down. What is the problem?
- [ ] There are too many of them
- [x] Hardly anyone presses them, and those who do are not a fair sample
- [ ] They are always wrong
---
Take them as a hint for reading, not as a measurement. A random sample is a measurement.
:::

::: recap
- Quality drifts without an error message.
- Alive, fast and cheap, good, like before.
- Mark a random sample every day.
- Every alarm has a meaning, a person and a first step.
:::
