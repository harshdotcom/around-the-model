---
title: Agents with a body
lead: Everything you have learned also holds for robots. Only that there is no "undo" when the cup is lying on the floor.
---
## From words to movements

You know: text in, tokens out. In a robot, a **VLA model** (vision, language, action) does the same: camera pictures and an order in, **movements** out.

```sketch w=600 h=200 alt="Two loops: a slow one that thinks and plans, once per second, and a fast one that moves, many times per second. Beneath it a safety layer without AI."
box(14,16,170,60,'plans: "first\nthe cup"',{c:'heap',fill:'heap',tc:'ink',size:17}); text(200,40,'slow, large model,',{size:16}); text(200,60,'about once a second',{size:16,c:'soft'}); arrow([99,80],[99,98]); box(14,102,170,46,'moves the arm',{c:'ref',fill:'ref',tc:'ink',size:17}); text(200,122,'fast, small model,',{size:16}); text(200,142,'many times a second',{size:16,c:'soft'}); box(14,158,560,36,'safety without AI: force, speed, emergency stop',{c:'mut',fill:'mut',tc:'ink',size:17}); box(414,20,160,120,'',{c:'dim'}); text(494,56,'camera, force,',{size:16,anchor:'middle'}); text(494,78,'joint angles',{size:16,anchor:'middle'}); text(494,112,'come back all the time',{size:13.5,c:'soft',anchor:'middle'})
```

- **VLA**: pictures and order in, movement out.
- **World model**: predicts what the world will look like after a movement. The robot can "try it out in its head".
- **World-action model**: does both at once. NVIDIA's GR00T 2 from November 2026 works like this.

## Why not simply a large model?

```python run type
def distance_blind(speed_m_s, delay_s): return speed_m_s * delay_s * 100
for name, delay in [("large rented model", 1.2), ("model on the robot", 0.124), ("motor control without AI", 0.001)]:
    print(f"{name:<27}{delay * 1000:>7.0f} ms   the hand moves {distance_blind(0.5, delay):>6.2f} cm blindly at half a metre per second")
```

Sixty centimetres without looking: that is a broken cup. So the fast part must run **on the robot**. 124 ms is the value that NVIDIA gives for a small version on a humanoid robot. ([NVIDIA](https://research.nvidia.com/labs/gear/gr00t-2)) [[reported]] The models usually predict a whole **series** of movements at once, so that it does not jerk.

## How far is it? Three honest numbers

- NVIDIA's robot solves **40%** of new tasks without practising, 71% with one demonstration, 95% with five. (Same source, own tests; the tasks were chosen from those that can be learned, as [an article](https://www.unite.ai/nvidia-introduces-gr00t-2-for-robots-learning-from-human-video/) notes) [[reported]]
- Google's model picks something up from a table in **68%** of cases, ties up a rubbish bag in 44%. ([Google](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/), July 2026) [[documented]]
- In a stress test, two well-known models fell to **0%** when objects were moved slightly. ([Survey](https://arxiv.org/pdf/2611.18372), November 2026) [[documented]]

Remember the [time horizon](@longer-tasks)? For robots, one company measured it too: about **7 minutes** at 50% progress, after 39 seconds eight months earlier. ([Physical Intelligence](https://www.pi.website/blog/pi1), own test) [[reported]]

## A bet

The researcher Jitendra Malik bets that by the end of 2027 robots will **not** be able to reliably shuffle cards, do up a small button, change a nappy or dice an onion finely. A robotics entrepreneur bets against it. ([Fortune](https://fortune.com/2026/12/16/physical-intelligence-unveils-a-new-robot-brain-as-openais-skydive-fuels-talk-of-a-chatgpt-moment-for-robotics/), December 2026) [[forecast]] What do you say? Write it in your [diary](@forecasts).

## What you can already do

| You have learned | With the robot it is called |
|---|---|
| [Agent loop](@agent-loop) | Perceive, plan, act |
| [Tools](@tool-design) | Skills such as "grasp" or "drive to" |
| [Sandbox](@what-sandbox) | Simulation |
| [Tests](@evals) | 100 attempts with different light and cups |
| [Permissions](@permissions) | Limits for force, speed, area |
| [Latency](@latency) | Whether the cup falls |

Only one thing is truly new: **physics**. Weight, friction, balance. That is what the next course is about.

::: predict Why does a robot need a safety layer that contains no AI at all?
---
Because a model can always be wrong, and here the mistake weighs 60 kilos. The limit "never faster than 25 cm per second beside a person" must hold even if the model sees nonsense, crashes or is [deceived](@injection) by a sign with writing on it. It is the same idea as the wall around the agent: **the last limit is code, or a switch, never a request to a model.**
:::

::: exercise A task on paper
"Bring me the blue cup." Take the task apart: what does the slow part do, what does the fast part do, what do you check after each step? Where can you still go back, where not?
---
Slow: Where is the kitchen? Which cup is meant? Is the path clear? Fast: drive, stretch out, grasp, hold upright. Checks: is something in the hand (force)? Is it blue (camera)? Has it arrived? No way back: when it is full and tips over. So before lifting: check whether there is something in it. Congratulations, this is an [agent plan with checks](@verification), just with a kitchen.
:::

::: quiz Why does the fast part have to run on the robot itself?
- [ ] Because of data protection
- [x] Because the way to a data centre and back takes too long for movements
- [ ] Because large models cannot process pictures
---
In one second, a hand travels half a metre or more.
:::

::: recap
- VLA: pictures and words in, movement out.
- Slow planning, fast moving, safety without AI.
- Impressive, but fragile: small changes are enough to fail.
- Your knowledge of agents carries over almost completely.
:::
