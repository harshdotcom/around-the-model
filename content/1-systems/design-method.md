---
title: How to design an AI system in seven questions
lead: On a white sheet of paper, most people begin with the model. Begin with the user and the mistake instead, and the model will nearly choose itself.
---
## The seven questions

```sketch w=600 h=300 alt="Seven questions in order: who and what, what if wrong, how many, which facts, which shape, how to know, how to run."
const q=[['1 Who does what?','soft'],['2 What if it is wrong?','mut'],['3 How many, how fast?','own'],['4 Which facts?','own'],['5 Which shape?','ref'],['6 How do we know?','ok'],['7 How does it live?','ok']];
q.forEach(([t,c],i)=>{const r=Math.floor(i/3),k=i%3; box(8+k*197,14+r*88,186,58,t,{c,fill:c,tc:'ink',size:16}); if(k<2&&i<6) arrow([196+k*197,43+r*88],[203+k*197,43+r*88])}); text(220,222,'the model is chosen last, by a test',{size:18,c:'heap'})
```

1. **Who does what with it?** One sentence with a person and a moment. "A customer on the phone wants to know where the parcel is."
2. **What happens when it is wrong?** Annoying, expensive, dangerous? Can it be undone? Who notices? This answer decides how many checks you need.
3. **How many, how fast, how much?** Requests in the busiest hour, the longest acceptable wait, the highest cost per request.
4. **Which facts does it need?** Where are they, how fresh, who may see them?
5. **Which shape?** No model, one call, a fixed chain, a search, an agent. Take the **first** one that can work.
6. **How will we know that it works?** The first 30 test tasks, before the first line of code.
7. **How does it live?** Traces, limits, plan B, updating, the person who is responsible.

Only now: which model? The cheapest one that passes the test from question 6.

## The design on one page

Write the answers down. A page like this prevents more trouble than a hundred slides:

```text
Name        Parcel answers on the phone
User        Customer, on the phone, a little annoyed
If wrong    Says the wrong day: annoying. Says somebody else's address: serious.
Load        400 calls in the busiest hour, answer within 1.5 s, at most 2 rupees per call
Facts       Order database (live). Only orders of the number that is calling.
Shape       No agent. Look up, then one small model phrases the sentence.
Test        40 recorded questions, 10 of them with a wrong name or an unknown number
Life        Trace per call, person takes over after 2 failed answers, owner: Meera
Not in it   Changing addresses, refunds
```

The last line, "Not in it", is the most important one. It protects the project from growing until it fails.

::: predict In which of the seven questions do most failed projects have an empty line?
---
Number 6. "We will see in the pilot" means: nobody has said what good means. Gartner's survey of October 2026 found that only 31% of the companies asked have rules for when a pilot goes into production, and 17% have rules for stopping. ([Gartner](https://www.gartner.com/en/newsroom/press-releases/2026-10-19-gartner-survey-finds-only-13-percent-of-cios-say-their-enterprise-has-realized-significant-or-transformational-value-from-ai)) [[reported]]
:::

## The ladder of shapes

| Step | Shape | Go one step up only if |
|---|---|---|
| 0 | A rule, a form, a search box | The input is free language |
| 1 | One model call | One call gets too much wrong |
| 2 | One call with looked-up facts | Several fixed steps are needed |
| 3 | A fixed chain of calls | The steps cannot be known beforehand |
| 4 | One agent with tools | One context is not enough, and the parts are independent |
| 5 | Several agents | |

Each step costs more money, more time and more effort for testing. The ladder leads through this course, too.

::: exercise Design it
A clinic wants an assistant that reminds patients of appointments and answers "May I eat before the blood test?". Answer questions 1, 2 and 5.
---
1: A patient at home, the evening before. 2: "Yes, eat" when it should be "no" ruins the test and may be harmful in other examinations. It is noticed only the next day. 5: The reminder is step 0, no model at all. The answer about eating: not a freely written answer, but the fixed text of the clinic for exactly this examination, looked up by the type of appointment. The model may at most recognise **which** question was asked. Everything else goes to a person.
:::

::: quiz Which sentence belongs at the beginning of a design?
- [ ] "We use a multi-agent system with ..."
- [x] "A customer on the phone wants to know where the parcel is"
- [ ] "The newest model can ..."
---
The other two are answers without a question.
:::

::: recap
- Seven questions: who, what if wrong, how many, which facts, which shape, how to know, how it lives.
- One page, with a line for what is **not** in it.
- Climb the ladder of shapes one step at a time.
- The model comes last, chosen by a test.
:::
