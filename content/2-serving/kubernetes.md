---
title: Containers and Kubernetes for models
lead: One server is a pet. Ten servers are a herd, and somebody has to count them. What Kubernetes does, and which three things are different for models.
---
## First the container

A **container image** is a package with your program and everything it needs, down to the exact version. "It works on my computer" becomes "it works everywhere the same". (What a container does and does not **protect** against is in part 5: [Your own container](@own-container).)

For a model server, take the maker's image and add as little as possible:

```text
FROM vllm/vllm-openai:v0.36.0        # an exact version, never "latest"
COPY start.sh /start.sh
USER 1000                            # not as administrator
ENTRYPOINT ["/start.sh"]
```

(Not run here.) The **weights** do not belong in the image. An image with 100 GB is hard to move. They lie on a fast disk or in a store, with their [fingerprint](@licences).

## Then somebody who counts

**Kubernetes** is a program that makes sure that what you have written down is true. You write: "three copies of this". If one dies, it starts another. If you write four, it adds one.

```sketch w=600 h=250 alt="A router receives requests and looks at queue and cache of three model servers. A controller compares the desired number, three, with the actual one."
box(10,96,90,54,'requests',{c:'soft',tc:'ink',size:18}); arrow([104,123],[146,123]); box(150,90,110,66,'router',{c:'ref',fill:'ref',tc:'ink'}); [0,1,2].forEach(i=>{box(350,20+i*62,130,50,'server '+(i+1),{c:'heap',fill:'heap',tc:'ink',size:18}); arrow([264,112+i*10],[346,45+i*62])}); box(500,82,90,66,'wanted: 3\nthere: 3',{c:'ok',tc:'ink',size:16}); text(150,186,'looks at queue\nand cache',{size:16,c:'soft'}); text(350,226,'if one dies, another starts',{size:17,c:'soft'})
```

```text
apiVersion: apps/v1
kind: Deployment
metadata: {name: granite}
spec:
  replicas: 3
  selector: {matchLabels: {app: granite}}
  template:
    metadata: {labels: {app: granite}}
    spec:
      containers:
      - name: server
        image: vllm/vllm-openai:v0.36.0
        args: ["--model", "/weights/granite-4.1-8b", "--max-model-len", "16384"]
        resources: {limits: {nvidia.com/gpu: 1}}
        readinessProbe:                     # only send work when it is ready
          httpGet: {path: /health, port: 8000}
          periodSeconds: 5
          failureThreshold: 120             # loading a model takes minutes
```

(Not run here.)

## Three things that are different for models

**1. Starting takes minutes.** An ordinary web server is ready in a second. A model has to load gigabytes. If you do not tell Kubernetes, it believes the server is dead, kills it, and starts again, for ever. Hence the patient `readinessProbe`.

**2. "Next one, please" is a bad router.** Distributing in turn ignores that one request may be a hundred times as heavy as another, and it destroys the [prefix cache](@paged-cache). Better: look at queue and cache of each server.

```python run type
servers = {"s1": {"waiting": 0, "knows": {"kaveri"}}, "s2": {"waiting": 1, "knows": {"lotus"}}, "s3": {"waiting": 6, "knows": {"kaveri", "lotus"}}}

def choose(beginning, bonus=3):
    """Few waiting is good, knowing the beginning is worth `bonus` places in the queue."""
    return min(servers, key=lambda s: servers[s]["waiting"] - bonus * (beginning in servers[s]["knows"]))

for customer in ["kaveri", "lotus", "new-customer"]:
    best = choose(customer)
    servers[best]["waiting"] += 1; servers[best]["knows"].add(customer)
    print(customer, "->", best)
```

There is a standard for this in Kubernetes, the **Inference Extension** of the Gateway API. Its central part, the `InferencePool`, is considered stable. ([Documentation](https://gateway-api-inference-extension.sigs.k8s.io/api-types/inferencepool/)) [[documented]]

**3. Stopping needs politeness.** A server that writes a two-minute answer must not simply be switched off. It gets no new requests, finishes the old ones, and then goes (**draining**).

## Do you need Kubernetes?

::: predict A company with 200 employees, one model on one card, one engineer. Kubernetes?
---
Probably not. One machine, the server as a service that restarts automatically, the front door in front of it, and a second machine as a reserve. Kubernetes pays off from several models, several teams and changing load. Before that, it is a second full-time job.
:::

::: exercise Every ten minutes a restart
A new model server is restarted every ten minutes and never gets ready. The log always ends at "loading weights, 71%". What is the reason?
---
Loading takes longer than the patience of the probe (here 120 × 5 s = 10 minutes). Raise `failureThreshold`, and above all speed up loading: a local fast disk instead of the network. Ten minutes for a start also means ten minutes of downtime after every failure.
:::

::: quiz Why do the weights not belong in the container image?
- [x] The image becomes huge, and every start and every update would have to move them
- [ ] Kubernetes forbids it
- [ ] The model would then be public
---
Program and weights also change at different times. Give each its own version.
:::

::: recap
- The image fixes the program. Weights lie next to it with a fingerprint.
- Kubernetes keeps the number of copies true.
- Models start slowly, need a clever router and a polite end.
- Do not take it before you need it.
:::
