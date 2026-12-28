---
title: Four designs
lead: Between "everything rented" and "everything in the cellar" lie four designs that prove themselves. Almost every sovereign system is one of them, or a mixture.
---
## Design 1: rented, with a customs office

A rented model, but no request goes out directly. A **gateway** of your own replaces names and numbers, writes the log, and can change the provider.

```sketch w=600 h=130 alt="Design one: app, own gateway that replaces names, then a rented model."
flow(12,30,[['your app','ref'],['own gateway:\nnames out','ok'],['rented model\nin your region','heap'],['names back in','ok']],{gap:30,bh:62,size:16.5})
```

```python run type
import re

class Customs:
    """Replaces recognisable data by placeholders, and puts it back in the answer. Finds patterns, NOT everything."""
    PATTERNS = {"MAIL": r"[\w.]+@[\w.]+\w", "PHONE": r"\b[6-9]\d{9}\b", "PAN": r"\b[A-Z]{5}\d{4}[A-Z]\b"}
    def __init__(self, names): self.table, self.names = {}, names
    def out(self, text):
        for kind, p in {**self.PATTERNS, "NAME": "|".join(map(re.escape, self.names))}.items():
            for hit in dict.fromkeys(re.findall(p, text)):
                key = next((k for k, v in self.table.items() if v == hit), f"<{kind}_{len(self.table) + 1}>")
                self.table[key] = hit; text = text.replace(hit, key)
        return text
    def back(self, text):
        for key, value in self.table.items(): text = text.replace(key, value)
        return text

c = Customs(names=["Asha Rao"])
sent = c.out("Asha Rao (asha.rao@example.in, 9876543210) asks about order 1723. My neighbour, the judge at the corner house, saw the parcel.")
print("goes out:", sent)
print("comes back:", c.back("Dear <NAME_3>, we will call you at <PHONE_2>."))
```

Look at the last sentence that goes out: "the judge at the corner house". No pattern finds that, and in a small town everybody knows who it is. So this is a **reduction** of risk, not anonymity.

**Good for**: internal data, a quick start. **Not for**: what must not leave at all.

## Design 2: two tracks

A classifier in front: harmless questions go to a strong rented model, confidential ones to a smaller one of your own.

```sketch w=600 h=170 alt="Design two: a router sends confidential questions to an own model and harmless ones to a rented one. In case of doubt, to the own one."
box(14,56,100,50,'question',{c:'soft',tc:'ink',size:18}); arrow([118,81],[166,81]); box(170,50,130,62,'confidential?',{c:'ok',fill:'ok',tc:'ink',size:17}); arrow([304,70],[376,40],{c:'mut'}); arrow([304,94],[376,124],{c:'ref'}); box(380,14,200,48,'own open model',{c:'heap',fill:'heap',tc:'ink',size:17}); box(380,102,200,48,'rented model',{c:'ref',fill:'ref',tc:'ink',size:17}); text(270,34,'yes, or unsure',{size:15,c:'mut'}); text(318,136,'no',{size:15,c:'ref'})
```

The best classifier is not a model, but the **place**: whatever comes from the folder "Personnel" is confidential, always. The danger: users find that the rented track answers better, and learn to phrase their questions in such a way that they land there.

## Design 3: own operation

Open model on your own or a national provider's machines, as in [part 2](@flow-map). Complete control, complete responsibility.

**Good for**: steady high load, strict secrecy. **You need**: at least three people, a second place for failures, a plan for the next generation of models.

## Design 4: without any network

**Air-gapped**: no cable to the outside. For power stations, ships, military, some archives. Everything comes in by a controlled way: models, updates, even the corrections of the operating system.

```python run type
import hashlib, hmac
KEY = b"checked in person, not sent by mail"
def pack(name, data): return {"name": name, "data": data, "print": hashlib.sha256(data).hexdigest(), "seal": hmac.new(KEY, name.encode() + data, hashlib.sha256).hexdigest()}
def lock_gate(p, allowed):
    if p["name"] not in allowed: return "refused: not announced"
    if hashlib.sha256(p["data"]).hexdigest() != p["print"]: return "refused: damaged"
    if not hmac.compare_digest(hmac.new(KEY, p["name"].encode() + p["data"], hashlib.sha256).hexdigest(), p["seal"]): return "refused: seal is wrong"
    return "into quarantine: test it, then release it"
good = pack("model-v7", b"weights ..."); bad = {**good, "data": b"weights .!."}
print(lock_gate(good, {"model-v7"}), "|", lock_gate(bad, {"model-v7"}), "|", lock_gate(pack("game", b"x"), {"model-v7"}))
```

(In reality, the seal is a signature with a pair of keys, so that the receiver does not hold a secret that can also be used to seal.)

The hard part is not the beginning but **year two**: who brings in security updates each month? A sealed room with old software is a trap for its owner.

## Comparison

| | 1 Customs | 2 Two tracks | 3 Own operation | 4 No network |
|---|---|---|---|---|
| Quality of the model | Highest | Mixed | Good | Good, becomes old |
| Time to the start | Weeks | Months | Months | A year |
| People | 1 | 2 | 3 to 6 | 6 and more |
| Data leaves the house | Reduced | Only the harmless | No | Impossible |

The figures on time and people are my rough estimates. [[assessed]]

::: predict In which design is a failure of the provider worst, and in which does nobody notice it?
---
Worst in design 1, if there is no second provider behind the gateway. In design 2, the own model takes over, with weaker answers. In 3, only the model's updates are missing. In 4, nobody notices, and for the same reason nobody notices if a security update is missing.
:::

::: exercise Choose the design
A hospital with 400 beds. Uses: (a) letters to patients, (b) general medical questions of the staff, (c) translating the canteen menu.
---
Design 2. (a) contains patient data: own track, letters are a task that a medium open model manages well. (b) without names, to the strong rented one, with sources, and a note that it is not a diagnosis. (c) rented. The classifier is the **program** from which the question comes, not a guess: the letter program only ever knows the own track.
:::

::: quiz What is the most reliable way to recognise confidential questions?
- [ ] A small model that estimates it
- [x] The place they come from, such as folder, program or department
- [ ] A question to the user each time
---
What you know, you do not need to guess.
:::

::: recap
- Customs office, two tracks, own operation, no network.
- Replacing names reduces the risk, it does not make anonymous.
- In case of doubt, to the own track.
- Without a network, updates become the main task.
:::
