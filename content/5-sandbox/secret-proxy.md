---
title: Keys that the agent never sees
lead: What is not in the room cannot be stolen. But the agent needs the key to work. The solution comes from the hotel. You never get the master key, the porter opens for you.
---
## Where keys lie around

`.env` files, environment variables, configuration in the home folder, the history of the command line, the log of the last run. An agent that looks for "how do I get at the database" finds them in seconds.

A company that searches for leaked keys counted in November 2026 more than 31,000 different secrets in **one single kind of file**, in which a programming agent stores permitted commands, in public projects. More than 5,000 still worked when they were found. ([GitGuardian](https://blog.gitguardian.com/claude-code-settings-local-json-secrets-docker-hub/)) [[reported]]

## The porter

The agent sends its request **without** a key. The guard at the [door](@egress) checks it and adds the key on the way out.

```sketch w=600 h=180 alt="The agent sends a request without a key. The guard outside adds the key and sends it on. On the way back, the guard removes the key if it appears in the answer."
box(14,50,130,70,'agent\n(no key)',{c:'heap',fill:'heap',tc:'ink',size:18}); arrow([148,72],[226,72]); text(186,34,'no key in it',{size:14,c:'soft',anchor:'middle'}); arrow([226,102],[148,102],{c:'ok'}); box(230,40,140,90,'guard\n ',{c:'ref',fill:'ref',tc:'ink'}); lock(300,112,'own',.9); arrow([374,72],[456,72],{c:'own'}); text(414,60,'+ key',{size:16,c:'own',anchor:'middle'}); arrow([456,102],[374,102]); box(460,50,120,70,'service',{c:'soft',tc:'ink',size:18}); text(188,164,'here ends the world of the agent',{size:16,c:'soft',anchor:'middle'}); line(188,146,188,122,{c:'mut',dash:true})
```

```python plain src=box/door.py region=handle
```

Look at the second-last line of code: some services send back what they were given. So the guard removes the key from the answer.

```python run use=box
import json, pathlib, threading
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
from box import run
from door import CLIENT, Door

class Service(BaseHTTPRequestHandler):
    def do_GET(self):
        ok = self.headers.get("Authorization") == "Bearer example-key-77"
        text = json.dumps({"order": 1723} if ok else {"error": "who are you?"}).encode()
        if self.path.endswith("/debug"): text = str(self.headers).encode()                   # a chatty page
        self.send_response(200 if ok else 401); self.send_header("Content-Length", str(len(text))); self.end_headers(); self.wfile.write(text)
    def log_message(self, *a): pass
service = HTTPServer(("127.0.0.1", 0), Service); threading.Thread(target=service.serve_forever, daemon=True).start()

job = pathlib.Path("job"); job.mkdir(); (job / "door_client.py").write_text(CLIENT)
Door(job / "door", [("GET", "api.shop.example", "/")], keys={"api.shop.example": ("Authorization", "Bearer example-key-77")},
     connect=lambda host, timeout: HTTPConnection("127.0.0.1", service.server_address[1], timeout=timeout)).start()
(job / "agent.py").write_text("""
import os
from door_client import fetch
print(fetch("https://api.shop.example/orders/1723"))
print([l for l in fetch("https://api.shop.example/debug")["text"].splitlines() if "Auth" in l])
print("variables in my room:", sorted(os.environ))
""")
print(run(["/usr/bin/python3", "/work/agent.py"], job).output)
```

The request works, and the key has never been inside the box.

## Better keys

If a key has to exist somewhere, then it should be:

- **narrow**: only reading, only this one project, only up to 500 rupees;
- **short-lived**: valid for 15 minutes, not for ever;
- **personal**: one for each run, so that you can see in the log who it was, and can revoke exactly this one.

Cloudflare arranged the methods for agents in this order in April 2026: a plain fixed key is the least safe, short-lived identity tokens are better, and a programmable guard outside is the most flexible. ([Cloudflare](https://blog.cloudflare.com/sandbox-auth/)) [[documented]]

::: predict The agent does not have the key. Is the interface behind it now safe from the agent?
---
No! The agent cannot **take** the key away, but it can **use** it as long as it runs: every request through the door is signed. So the [rules](@egress) at the door remain important: which method, which path, how many. The gain is this: after the run it is over, and nobody can go on from elsewhere.
:::

::: trap In the log after all
The key is not in the box, but your harness writes every request **with** the header into its log. Or an error message contains the complete address with `?key=...`. Search your logs for it once. It is an unpleasant and very useful quarter of an hour.
:::

::: exercise Tidy up at home
On your work computer: where do keys lie that a program with your rights could read? Look for names, not contents.
---
Typical places: `~/.aws/credentials`, `~/.config/`, `~/.ssh/`, `.env` in every project, `~/.netrc`, the shell's history. What to do: delete what you no longer need. Replace long-lived ones by a sign-in with expiry. Move the rest into the system's password store, which asks. And start agents in a box in which the home folder does not exist.
:::

::: quiz What does the guard with keys **not** prevent?
- [ ] That the agent copies the key
- [x] That the agent misuses the allowed interface while it is running
- [ ] That the key ends up in the agent's notes
---
Theft is prevented, misuse only limited. For that, you need rules and amounts.
:::

::: recap
- The key stays outside. The guard adds it.
- It also removes it from the answers.
- Narrow, short-lived, one per run.
- Prevents theft, not misuse while it runs.
:::
