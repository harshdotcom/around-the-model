---
title: "Design 3: a voice on the telephone"
lead: In a conversation, a pause of one second feels long. This design is a hunt for milliseconds, and it shows why the parts must overlap.
---
## The task

A clinic gets 500 calls a day, most of them to make or move an appointment. A voice should do this, in Hindi, English and Marathi, and pass everything else on to a person.

**The hard limit:** People answer each other after a fraction of a second. If the machine needs much more than a second, callers speak again, both talk at once, and the call falls apart.

## One after the other is too slow

The chain: notice that the caller has finished, turn speech into text, let the model think, turn text into speech, send it over the line.

```python run type
steps = {"notice the end of the sentence": 500, "speech to text": 300, "model, first token": 450,
         "model, rest of the sentence": 400, "text to speech, first sound": 200, "telephone line": 150}
print("one after the other:", sum(steps.values()), "ms")

overlap = {"notice the end (shorter, smarter)": 250, "speech to text (runs along while they speak)": 50,
           "model, first token (small model, cached prompt)": 250, "first five words": 80,
           "text to speech, first sound (starts with five words)": 150, "telephone line": 150}
print("overlapping:        ", sum(overlap.values()), "ms")
```

The numbers are assumptions for the plan. Yours come from a measurement. But the shape is always the same: **two seconds become less than one**, not because a part became faster, but because it starts before the previous one has finished.

```sketch w=600 h=220 alt="Above, five steps one after the other. Below, the same steps overlap like roof tiles and finish in half of the time."
[[10,90],[100,60],[160,90],[250,80],[330,50],[380,40]].forEach(([x,w],i)=>box(x,30,w-4,34,'',{c:i==2||i==3?'heap':'ref',fill:i==2||i==3?'heap':'ref'})); text(430,54,'answer begins',{size:17,c:'mut'});
[[10,50],[20,60],[62,54],[92,46],[114,40],[140,40]].forEach(([x,w],i)=>box(x,100+i*17,w,14,'',{c:i==2||i==3?'heap':'ref',fill:i==2||i==3?'heap':'ref'})); text(200,150,'answer begins here',{size:17,c:'ok'}); text(200,180,'every step starts early',{size:17,c:'soft'})
```

## Decisions

- **A small model**, because speed counts more than cleverness here. The conversation is narrow.
- **The rules stand at the beginning** of the prompt and never change, so the [cache](@caching) works.
- **Short sentences.** "Tuesday at ten or at four?" instead of a list of eleven times. Nobody can remember a list on the phone.
- **Being interrupted is normal.** When the caller speaks, the voice stops within a fraction of a second, and the system notes what was **really heard**, not what was written.

```python run type
said = "We have Tuesday at ten or Wednesday at four".split()
interrupted_after_words = 4
heard = " ".join(said[:interrupted_after_words])
print("the model must know that the caller heard only:", repr(heard))
```

If you forget this, the model believes that the caller knows about Wednesday.

- **Filling words with sense.** If a lookup takes longer: "One moment, I am looking at the calendar." This is honest and gives you two seconds.

## Safety

- It says at the beginning that it is a machine, and that "person" works at any time.
- Before booking, it **repeats** name, day and time. Names are misunderstood most often. "Sharma with S-H" is not a luxury.
- No medical advice. For certain words (chest pain, breath, bleeding), a **fixed rule** in the code connects to a person at once. Not the model.
- Recordings are health data. As short as possible, and with consent.

::: predict Tests with recordings from the office show 96% right bookings. On the first day in real use it is 78%. Why?
---
Street noise, bad lines, dialects, children in the background. Sierra measured this gap for voice agents: 31 to 51% of the tasks solved with clean sound, 26 to 38% with realistic sound, on its own difficult test. ([Sierra, March 2026](https://sierra.ai/blog/bench-advancing-agent-benchmarking-to-knowledge-and-voice)) [[reported]] So test with real, noisy recordings, with permission.
:::

## The bill in minutes

::: hand How many lines?
500 calls a day, 60 in the busiest hour, 2.5 minutes each. How many calls at the same time on average? With reserve?
---
[Little](@queues): 60 per hour × 2.5 / 60 = **2.5 at the same time**. At random moments, it will sometimes be 6 or 7. So plan for 8, and let number 9 go directly to a person.
:::

::: exercise Which part would you speed up?
Your measurement: end of the sentence 700 ms, text 80, first token 250, sound 160, line 150. Where do you start?
---
With the 700 milliseconds of waiting to see whether the caller has really finished. This is half of the total. Use the content: after "My name is ..." wait longer, after "yes" shorter. No faster model could have helped as much.
:::

::: quiz Why does the text-to-speech part start before the sentence is complete?
- [ ] It sounds more natural
- [x] So that the caller hears the first sound while the model is still writing
- [ ] Because the model would otherwise stop
---
Overlapping is the main trick for all chains with a hard time limit.
:::

::: recap
- In a conversation, about one second is the whole budget.
- Overlap the steps instead of making each one a little faster.
- Interruptions are normal: remember what was really heard.
- Emergencies are caught by fixed rules, never by the model.
:::
