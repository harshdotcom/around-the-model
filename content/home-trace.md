::: trace Watch the code around a model catch a mistake
```python run
def toy_model(notes):                 # a stand-in, not a real model
    if "refused" in notes[-1]:
        return ("ask_person", 4999)
    return ("refund", 4999)

notes = ["Customer wants a refund for order 17"]
for step in range(3):
    tool, amount = toy_model(notes)
    if tool == "refund" and amount > 1000:
        notes.append("refused: over the limit")
        continue
    print("allowed:", tool)
    break
```
@ 1-4 | The **model** reads what has happened so far and proposes the next action. It cannot do anything by itself. It only writes text.
```sketch w=600 h=180 alt="The notes go into the model. Out comes a proposal: refund 4999."
box(20,60,150,60,'notes so far',{c:'own',fill:'own',tc:'ink'}); arrow([174,90],[226,90]); box(230,50,120,80,'model',{c:'heap',fill:'heap',tc:'ink',size:22}); arrow([354,90],[406,90]); box(410,60,170,60,'refund 4999',{c:'soft',tc:'ink'})
```
@ 9-11 | Ordinary code stands between the proposal and the world. The amount is over the limit, so it refuses and **writes down why**.
```sketch w=600 h=180 alt="A check stops the refund and sends the reason back to the notes."
box(20,60,150,60,'refund 4999',{c:'soft',tc:'ink'}); arrow([174,90],[226,90]); box(230,50,130,80,'check',{c:'ok',fill:'ok',tc:'ink',size:22}); cross(420,90,14); text(445,96,'money stays',{size:18}); arrow([295,134],[180,160],{c:'own',bend:-.1}); text(20,170,'reason goes back',{size:18,c:'own'})
```
@ 7-8 | Next turn, the model reads the refusal and proposes something else. The loop, the check and the notes are the **harness**. They are most of this course.
```sketch w=600 h=180 alt="A loop: model, check, notes, and back to the model. This time the action ask a person is allowed."
box(20,60,120,60,'model',{c:'heap',fill:'heap',tc:'ink'}); arrow([144,90],[196,90]); box(200,60,120,60,'check',{c:'ok',fill:'ok',tc:'ink'}); arrow([324,90],[376,90],{c:'ok'}); box(380,60,190,60,'ask a person',{c:'ref',fill:'ref',tc:'ink'}); arrow([260,124],[84,124],{bend:-.22}); text(120,172,'notes',{size:18,c:'own'})
```
:::
