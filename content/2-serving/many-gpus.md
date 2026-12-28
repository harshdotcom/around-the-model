---
title: One model on several cards
lead: If a model does not fit on one card, you cut it. Along which line you cut decides how much the cards have to talk to each other.
---
## Three ways to use more cards

```sketch w=600 h=230 alt="Copies: each card holds the whole model. Layers: card one holds the first half of the layers, card two the second. Slices: each card holds a slice of every layer."
[['copies','ok',10],['by layers','ref',210],['by slices','heap',410]].forEach(([t,c,x])=>text(x+80,26,t,{size:20,anchor:'middle',c}));
[0,1].forEach(k=>{for(let l=0;l<4;l++) box(14+k*84,44+l*30,68,24,'',{c:'ok',fill:'ok'})}); [0,1].forEach(k=>{for(let l=0;l<4;l++){const on=(k==0)==(l<2); if(on) box(214+k*84,44+l*30,68,24,'',{c:'ref',fill:'ref'})}}); arrow([284,100],[298,112],{c:'soft'}); [0,1].forEach(k=>{for(let l=0;l<4;l++) box(418+k*74,44+l*30,60,24,'',{c:'heap',fill:'heap'})}); for(let l=0;l<4;l++) line(480,56+l*30,490,56+l*30,{c:'mut',sw:2.4});
text(90,190,'more users',{size:17,anchor:'middle',c:'soft'}); text(290,190,'it fits',{size:17,anchor:'middle',c:'soft'}); text(490,190,'it fits, and is faster',{size:17,anchor:'middle',c:'soft'}); text(490,214,'they talk after every layer',{size:16,anchor:'middle',c:'mut'})
```

1. **Copies** (data parallel). Each card has the whole model. Twice the cards, twice the users. No talking. Always the first choice if the model fits.
2. **By layers** (pipeline parallel). Card one does layers 1 to 40, card two 41 to 80. They pass on only one small package. The token still has to visit both, so a single answer does not become faster.
3. **By slices** (tensor parallel). Each card has a part of **every** layer. All work at the same time, so the answer becomes faster too. But after every layer they have to exchange results.

For slices, the cards need a very fast connection. Within one machine NVIDIA's cards have NVLink for this. Over an ordinary network, slices are hopeless.

## Talk costs time

```python run type
def one_token(cards, layers=80, compute_ms=20.0, talk_us=15):
    """A simple model: computing is shared, talking comes on top (twice per layer)."""
    talk = 0 if cards == 1 else 2 * layers * talk_us / 1000
    return compute_ms / cards + talk

for name, talk in [("fast link inside the machine", 15), ("ordinary network", 200)]:
    times = [one_token(c, talk_us=talk) for c in [1, 2, 4, 8]]
    print(f"{name:<30}", "  ".join(f"{t:5.1f} ms" for t in times))
```

The numbers are invented, the shape is typical: with a fast link, doubling helps, but less each time. With a slow one, it gets **worse** than with a single card.

::: predict A 70B model at 8 bits needs 70 GB plus 40 GB of cache. You have cards with 80 GB. How do you cut?
---
110 GB on two cards, by slices inside one machine: 55 GB each. If the load grows, take **another pair** as a copy instead of cutting over four cards. A good rule: cut as little as necessary, copy as much as possible.
:::

In vLLM the number of slices is `--tensor-parallel-size`. It must divide the number of attention heads evenly, so usual values are 1, 2, 4 and 8. For models over several machines, Kubernetes has a building block that starts and stops such a group together, [LeaderWorkerSet](https://lws.sigs.k8s.io/docs/overview/).

::: trap One card dies
If a model is cut over eight cards and one fails, all eight stand still. Eight copies on eight cards would lose an eighth of the capacity. So large, cut models need a complete second group as a reserve. That doubles the bill, and it belongs into the plan.
:::

::: exercise A trillion parameters
A model with 1,000 GB at 8 bits. Cards with 180 GB, 90% usable, and 300 GB of cache wanted. How many cards at least, and how many do you take?
---
(1,000 + 300) / 162 = 8.02, so at least 9. As slices go in 1, 2, 4, 8, 16: **16**, or 8 cards with less cache (8 × 162 = 1,296 GB, so 296 GB of cache). Almost everybody would take 8 and a slightly smaller cache. Such rounding decides about a lot of money.
:::

::: quiz Your model fits on one card, and you get twice as many users. What do you do?
- [x] A second copy on a second card
- [ ] Cut the model over two cards by slices
- [ ] Cut it by layers
---
Copies do not talk to each other, and if one fails, the other goes on.
:::

::: recap
- Copies for more users, slices or layers when it does not fit.
- Slices make each answer faster, but need a very fast connection.
- Cut as little as necessary, copy as much as possible.
- A cut model fails as a whole. Plan the reserve.
:::
