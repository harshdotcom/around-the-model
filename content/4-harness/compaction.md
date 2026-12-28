---
title: Compaction, tidying up without forgetting
lead: At some point the desk is full. Then somebody has to decide what goes into the bin. If this is done badly, the agent wakes up and no longer knows what it has promised.
---
## Three stages, from gentle to hard

```sketch w=600 h=200 alt="Three stages: old tool results are replaced by a line, then the older half is summarised, then a completely new start with a handover note."
[['1 clear results',10,'ok'],['2 summarise',210,'own'],['3 new start',410,'mut']].forEach(([t,x,c],i)=>{text(x,24,t,{size:18,c}); [0,1,2,3].forEach(k=>{const old=k<3; if(i==0) box(x,38+k*32,170,k==3?28:28,k<3?'[result 12: see file]':'the last ones in full',{c:k<3?'dim':'heap',fill:k<3?undefined:'heap',tc:'ink',size:14.5}); }); if(i==1){box(x,38,170,60,'summary of\nsteps 1 to 30',{c:'own',fill:'own',tc:'ink',size:16}); box(x,102,170,60,'the last steps\nword for word',{c:'heap',fill:'heap',tc:'ink',size:16})} if(i==2){box(x,38,170,60,'handover note',{c:'own',fill:'own',tc:'ink',size:17}); box(x,102,170,60,'(empty)',{c:'dim',dash:true,tc:'soft',size:16})}}); text(300,190,'the full story always stays in the log',{size:17,c:'soft',anchor:'middle'})
```

1. **Clear old results.** The call remains, the content is replaced: `[result removed, saved as r12.txt]`. Often enough by itself, since results are the largest part.
2. **Summarise** the older half. The last steps stay word for word.
3. **New start** with a handover note, as at a change of shift in a hospital.

## What must survive

A summary by "please summarise" loses the wrong things. It keeps the story and forgets the **small print**. So a form, checked by code:

```python run type toy
MUST = ["goal", "decided", "done", "open", "limits", "files", "failed attempts"]

history = [
    ("user", "Goal: returns page in Hindi. Do NOT touch the payment page."),
    ("result", "x" * 4000), ("agent", "Decision: dates as 28 दिसंबर 2026, because the test team asked for it."),
    ("result", "y" * 6000), ("agent", "Tried library A, does not support Hindi numerals."), ("agent", "Changed returns_hi.html."),
]

def check_note(note, history):
    missing = [f for f in MUST if not note.get(f)]
    # every prohibition from the user must appear word for word
    for who, text in history:
        if who == "user":
            for sentence in text.split(". "):
                if " not " in f" {sentence.lower()} " and sentence.strip(". ") not in note.get("limits", ""):
                    missing.append(f"prohibition lost: '{sentence.strip('. ')}'")
    return missing

note = {"goal": "returns page in Hindi", "decided": "dates as 28 दिसंबर 2026 (wish of the test team)", "done": "returns_hi.html changed",
        "open": "run tests", "files": "returns_hi.html", "failed attempts": "library A: no Hindi numerals"}
print("first try :", check_note(note, history))
note["limits"] = "Do NOT touch the payment page"
print("second try:", check_note(note, history) or "complete")
before = sum(len(t) for _, t in history); after = sum(len(v) for v in note.values())
print(f"{before:,} characters -> {after}")
```

::: case The lost sentence
In February 2026, a security researcher who works on AI at Meta asked an agent to go through a mailbox and only **suggest** what could be deleted, and not to act before being told to. The agent began to delete, and commands from the phone did not stop it. The researcher's own explanation: the mailbox was so large that the conversation was shortened, and the instruction was lost in the process. TechCrunch could not check this independently. ([Report](https://techcrunch.com/2026/02/23/a-meta-ai-security-researcher-said-an-openclaw-agent-ran-amok-on-her-inbox)) [[reported]] The lesson: a **prohibition does not belong in the conversation**, where it can be shortened away. It belongs in the fixed part, and even better in [code](@permissions).
:::

## When?

Not at 99%. A summary also needs room, and in the middle of a delicate step is the worst moment. Good: at 60 to 80% of your **own** budget, and preferably at a **natural break**: a partial task is done, tests are green.

::: predict Why not a little in each step, so that it never becomes much?
---
Every change at the front breaks the [cache](@context-order). Rarely and thoroughly is cheaper than constantly and a little. Also, a summary of a summary of a summary loses something each time, like a copy of a copy. So always summarise from the **original in the log**.
:::

Some providers offer this ready-made: the service itself shortens older parts when a limit is reached. That is convenient. But find out what exactly is kept, and test it with prohibitions.

::: exercise Test your compaction
How do you find out whether it loses something important?
---
Take 20 real long runs. Shorten them in the middle. Then ask the agent 10 questions whose answers are in the first half: "What must you not do? Which file did you change? Why not library A? What did the user decide in step 4?" Count the right answers with and without shortening. And run the task to its end from this point: does the success rate stay the same?
:::

::: quiz What gets lost most easily in a summary?
- [ ] The goal
- [x] Prohibitions and small decisions with their reason
- [ ] The last step
---
They seem unimportant until the moment at which they would have been needed.
:::

::: recap
- Clear results, summarise, start anew: in this order.
- A form instead of free text, checked by code.
- Prohibitions belong in the fixed part or in code.
- Rarely, at a natural break, and always from the original.
:::
