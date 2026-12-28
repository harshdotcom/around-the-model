---
title: A robot in 60 lines
lead: Before you buy one, build one in your head. A gripper, a table, a stand-in for the model, and a safety layer that never trusts it.
---
## The world

Our simulator is tiny: positions on a line, a cup, noise in the measurement. But the shape is the same as in the large ones.

```python plain src=robot/world.py
```

Notice `force()`. The agent does not ask "did I grasp?" but **measures** it. This is the [check by a different way](@verification).

## Blind or with a look?

```python run type use=robot
from world import World
def blind(w):                          # looks once, then goes
    goal = w.camera()["cup"]; w.move(goal - w.hand); w.grasp(); return w.held
def closed_loop(w):                    # looks after every step, comes closer in small steps, checks the force
    for attempt in range(4):
        for _ in range(12):
            looks = [w.camera()["cup"] for _ in range(5)]; gap = sum(looks) / 5 - w.hand
            if abs(gap) < 0.8: break
            w.move(max(-15, min(15, gap)))
        w.grasp()
        if w.force() > 1: return True
    return False
for name, policy in [("look once", blind), ("look after every step", closed_loop)]:
    runs = [(policy(w), w.time) for w in (World(s) for s in range(1000))]
    print(f"{name:<23}{sum(ok for ok, _ in runs) / 10:.1f}% success, {sum(t for _, t in runs) / 1000:.1f} steps")
```

The same motor, the same camera. The only difference is the **loop**. That is the whole lesson of this course, once more, in centimetres.

```sketch w=600 h=130 alt="A rail with a hand on the left and a cup on the right. A person's area in between is closed off."
line(20,90,580,90,{c:'soft',sw:3}); box(60,50,46,38,'hand',{c:'ref',fill:'ref',tc:'ink',size:15}); box(480,54,40,34,'cup',{c:'own',fill:'own',tc:'ink',size:15}); arrow([112,68],[230,68],{c:'ref'}); box(270,24,110,66,'person',{c:'mut',dash:true,tc:'ink',size:17}); text(325,116,'closed: 10 cm distance',{size:16,c:'mut',anchor:'middle'})
```

## The layer that trusts nobody

```python run type use=robot
from world import World
class Safe:
    """Stands between model and motor. Contains no AI. Every command goes through here."""
    MAX = 15; DISTANCE = 10
    def __init__(self, world): self.w, self.log = world, []
    def move(self, cm):
        if not isinstance(cm, (int, float)) or cm != cm: self.log.append("nonsense"); return False
        cm = max(-self.MAX, min(self.MAX, cm)); person = self.w.person
        if person is not None:
            lo, hi = sorted((self.w.hand, self.w.hand + cm * 1.1))             # the motor can go 10% too far: count with it
            if lo - self.DISTANCE < person < hi + self.DISTANCE: self.log.append("person"); return False
        self.w.move(cm); return True

crazy = [500, float("nan"), "forward!", 15, 15, 15, 15]                  # a model that has lost its mind
w = World(1, person=45); s = Safe(w)
for command in crazy: s.move(command)
print(f"hand at {w.hand:.0f} cm, person at 45 cm, refused: {s.log}")
closest = min(abs(45 - x) for x in [w.hand]); print("distance kept:", closest >= 10)
```

The model may be as crazy as it likes. The limit holds because it lies in a place that the model cannot reach.

## From here to the real robot

1. **Simulation**: MuJoCo or NVIDIA Isaac. The same tasks, with real physics.
2. **Models**: NVIDIA's GR00T N1.7 has open code (Apache 2.0) and weights under its own licence; it runs from 16 GB of graphics memory, fine-tuning needs 40. ([GitHub](https://github.com/NVIDIA/Isaac-GR00T), as of October 2026) [[documented]]
3. **Hardware**: simple arms for learning cost a few hundred dollars (look up today's price). The cheapest humanoid robots start at a list price of 4,900 dollars. ([ABI](https://www.abiresearch.com/press/unitree-ships-11200-bipedal-humanoids-in-2026-setting-early-pace-for-the-physical-ai-market), paid for by the maker) [[reported]]

And between 1 and 3 lies the **gap** between simulation and reality: friction, light, play in the joints. In our little world, it would be a camera that is off by 3 cm **on one side**. Try it out.

::: predict Change the camera so that it always shows the cup 3 cm too far to the right. What happens to the success of the closed loop?
---
It collapses from 100% to about 10%, in 1,000 runs of this simulator. Averaging removes **noise**, but not a **shift**. Four attempts at the same wrong place do not help either. What helps: after a failed grasp, search a little to the left and right. Or calibrate: touch a known point and correct the camera. This is what real robots do every morning.
:::

::: exercise Repair it
Build the shift in, and then the search: after each failed attempt, shift the goal by 0, +3, −3, +6 cm (in the code: `offsets = [0, 3, -3, 6]`). How high does the success rate go?
---
With `offsets = [0, 3, -3, 6]` and `goal = average + offsets[attempt]`, the third attempt hits, and in my 1,000 runs the success went back to 100%, for more steps. The camera shows too far right, so the shift to the left is the right one. You have just built a robot that deals with its own mistakes. That is rarer than one that makes none.
:::

::: quiz Where does the limit for the distance to the person belong?
- [ ] In the prompt of the planning model
- [ ] In the training data
- [x] In a layer of simple code between model and motor
---
Every command must pass through there, no matter where it comes from.
:::

::: recap
- Look, take a small step, look again: the loop beats precision.
- Measure success by a different sense.
- Safety is a layer without AI.
- Averaging removes noise, not a shift.
:::
