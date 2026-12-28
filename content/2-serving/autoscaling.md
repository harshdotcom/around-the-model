---
title: Grow and shrink with the load
lead: During the day you need eight servers, at night one. Switching on is easy. Switching on **in time** is the art, because a model takes minutes to wake up.
---
## By which signal?

The usual signal for web servers is the load of the processor. For models it is useless: a graphics card shows almost 100% even with a single user. Google's guide says so too, and recommends the **length of the queue**, with a start value of 3 to 5 waiting requests per server. An example by Amazon uses 25. ([Google](https://docs.cloud.google.com/kubernetes-engine/docs/best-practices/machine-learning/inference/autoscaling), [AWS](https://docs.aws.amazon.com/eks/latest/userguide/ml-inference-autoscaling-hpa-keda.md)) [[documented]]

Such a difference tells you: there is no right value for everybody. Measure your own.

## The cold start

What has to happen until a new server helps?

```sketch w=600 h=150 alt="A chain: find a machine, load the image, load the weights, warm up, then ready."
flow(8,24,[['find a\nmachine','soft'],['load the\nimage','ref'],['load the\nweights','heap'],['warm up','heap'],['ready','ok']],{gap:24,bh:60,size:17}); text(10,120,'minutes in total, and during this time the queue grows',{size:18,c:'mut'})
```

For a small 8B model, NVIDIA measured only the part from loading to ready: 66 seconds from an ordinary cloud disk, 35 with a faster loader, 23 directly from the store. ([NVIDIA](https://developer.nvidia.com/blog/reducing-cold-start-latency-for-llm-inference-with-nvidia-runai-model-streamer), 2025) [[reported]] For large models it is many times that.

## Simulate a morning

```python run type
def morning(start_minutes, threshold, keep):
    servers, starting, queue, worst, cost = keep, [], 0.0, 0.0, 0
    for minute in range(180):
        arriving = 60 + 440 * min(1, max(0, (minute - 30) / 30))     # from 60 to 500 per minute within half an hour
        servers += sum(1 for t in starting if t == minute)
        starting = [t for t in starting if t > minute]
        queue = max(0, queue + arriving - servers * 80)               # one server does 80 per minute
        if queue / servers > threshold and len(starting) < 4:
            starting.append(minute + start_minutes)
        worst = max(worst, queue / (servers * 80)); cost += servers
    return worst, cost / 60

for name, args in [("start 10 min", (10, 5, 1)), ("start 2 min", (2, 5, 1)), ("start 10 min, 4 always on", (10, 5, 4)), ("7 always on", (10, 5, 7))]:
    wait, hours = morning(*args)
    print(f"{name:<27} longest wait {wait:4.1f} min, {hours:4.1f} server hours")
```

You see the trade: waiting time against server hours. A faster start is better than both.

## Four tools against the cold start

1. **Start faster.** Weights on a local fast disk, small image, warm-up stored.
2. **Keep a base.** Never go down to zero if a person is waiting.
3. **Know the day.** If the rush comes at 9 every day, start at 8:40. A clock beats every clever rule.
4. **An overflow.** While the new server wakes up, send the surplus to a hosted model, if data and [plan B](@failures) allow it.

And **slowly down**: quickly up (after 30 seconds of queue), slowly down (after 5 to 10 minutes without). Otherwise it swings up and down.

::: predict Somebody sets the lower limit to zero to save money at night. At 3:00 a customer in another time zone writes. What do they experience?
---
Minutes of waiting, or an error, because in Kubernetes a service without a running copy does not collect requests by itself. Scaling to zero is good for internal tools and night jobs with a real queue in front, not for a chat.
:::

::: exercise Diwali again
You know that the load quadruples on one day. Write a plan with times.
---
Two weeks before: test with four times the load, reserve cards. The day before, evening: start the servers and warm them up. On the day: a person watches the queue; overflow to the hosted model is switched on; long answers are limited. The day after: back slowly, and write down what really happened. No automation replaces the calendar.
:::

::: quiz By which signal do you scale a model server?
- [ ] Load of the graphics card
- [x] Waiting requests per server
- [ ] Number of registered users
---
It says directly what you want to avoid: that somebody waits.
:::

::: recap
- The queue is the signal, the load of the card is not.
- A cold start takes minutes. Make it faster or start earlier.
- Up quickly, down slowly, never to zero where people wait.
- Simulate your day before you pay for it.
:::
