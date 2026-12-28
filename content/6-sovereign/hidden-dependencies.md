---
title: Hidden dependencies
lead: The model is open, the servers stand in your own cellar. And then everything stops, because a licence server abroad does not answer. Look for the threads that nobody has drawn.
---
## Pull the plug

The best test for sovereignty costs nothing: disconnect the system from the outside world for **one day** (in the test environment) and see what stops. Typical finds:

- the container fetches its image from a public registry at each start;
- the model server asks a model page for the newest version;
- certificates cannot be renewed;
- the sign-in runs through a service abroad;
- the clock goes wrong, because the time server is missing;
- the monitoring lies with a foreign provider, so at the moment of the fault you are blind.

```python run type
import re
config = """
image: registry.example.com/vllm/server:latest
model: hub.example.org/some-lab/model-27b
login: https://accounts.example.net/oauth
time: pool.ntp.example
metrics: https://eu.monitor.example.com/v1
licence_check: https://licence.vendor.example/ping every 72h
database: db.internal
package_index: https://packages.example.org/simple
"""
OURS = (".internal",)
def outside(text):
    for line in text.strip().splitlines():
        key, value = line.split(": ", 1)
        host = re.search(r"(?:https?://)?([\w.-]+\.[a-z]+)", value)
        if host and not host.group(1).endswith(OURS):
            fixed = "latest" not in value and not key.startswith(("model", "package"))
            yield key, host.group(1), "" if fixed else "and the version is not fixed"
finds = list(outside(config))
for key, host, note in finds: print(f"{key:<15}{host:<28}{note}")
print(len(finds), "threads to the outside")
```

For each thread: an own **copy** (images, packages, models), an own **service** (sign-in, time), or a deliberate "we accept this".

```sketch w=600 h=200 alt="A server in your own cellar with threads to the outside: image, sign-in, time, licence, updates. Each thread can be cut by somebody else."
box(200,60,200,80,'own server,\nopen model',{c:'ok',fill:'ok',tc:'ink',size:19}); [['images',20,20],['packages',20,150],['licence check',450,20],['sign-in',450,150],['time',20,85],['updates',450,85]].forEach(([t,x,y])=>{box(x,y,124,36,t,{c:'mut',tc:'ink',size:16}); arrow([x<200?148:446,y+18],[x<200?196:404,100],{c:'mut'})})
```

## The thread called export

Chips for AI are subject to the export law of the USA, whoever sells them. State at the end of 2026, after the rules of 19 November: for India, **no** general licence by country is demanded for these chips; for some neighbouring regions it is. In addition, there are now rules for **remote access**: data centres abroad need a permit if they rent large amounts of computing power to companies with headquarters in China. ([Akin](https://www.akingump.com/en/insights/alerts/bis-issues-interim-final-rule-restricting-remote-access-to-advanced-semiconductors-adding-five-countries-to-advanced-computing-license-requirements-and-formally-rescinding-ai-diffusion-rule), [Norton Rose Fulbright](https://www.nortonrosefulbright.com/en/insights/publications/2026/12/us-expands-advanced-computing-export-controls-to-address-remote-access-and-diversion-risks)) [[reported]]

The content changes every few months. What remains is the insight: this is a **permission that another government can change**. Two years ago, India was in a group with an upper limit. ([Business Today](https://www.businesstoday.in/technology/story/geopolitics-of-gpus-how-the-us-india-interim-deal-shields-new-delhis-ai-ambitions-515600-2026-02-11)) [[reported]] So: what stands in your rack is yours. What has only been ordered is hope.

## The thread called person

One employee knows how the cluster is started. One has the password for the certificates. This is the most common hidden dependency of all, and the cheapest to repair: write it down, two people for everything, one day a year on which the **other** person does it.

::: predict You have downloaded an open model. The maker disappears from the market tomorrow. What goes on working, and what does not?
---
This version works for ever. What is missing: corrections, the next version, help with faults in the model server, and at some point a version that fits new chips. After about a year, it is noticeably behind the others. So no emergency, but a reason to be able to [change](@exit-plan) within weeks.
:::

::: exercise Your day without the outside
Plan a test for a system you know: what do you disconnect, for how long, who watches, when do you break off?
---
In the test environment. Block all outgoing connections by the firewall, for 24 hours, with a restart **in the middle**: many threads only show themselves at the start. Before, everybody writes down what they expect will stop. Break off if data could be damaged. Afterwards, a list with three columns: thread, how bad, what we do. The surprises are more valuable than the expected ones.
:::

::: quiz Why should the test include a restart?
- [ ] To delete the cache
- [x] Because many connections are only needed at the start, such as images, licences and models
- [ ] Because tests need a pause
---
A running system often hides its threads for weeks.
:::

::: recap
- Disconnect it for a day, with a restart.
- Own copies of images, packages, models. Fixed versions.
- Export rules are a permission by others, and change.
- The most common hidden dependency is a single person.
:::
