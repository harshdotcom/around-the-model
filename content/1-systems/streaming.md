---
title: Show the text while it is written
lead: Ten seconds of silence feel broken. Ten seconds of growing text feel fine. Streaming costs nothing extra, but it changes what you can check.
---
## Same work, different feeling

The model produces the answer token by token anyway. **Streaming** passes each piece on at once, instead of waiting for the last one.

The usual way is **server-sent events**: the connection stays open, and the server writes one short line starting with `data:` for each piece. Let us watch our stand-in do it and measure both ways.

```python run type vary use=standin
import json, threading, time, urllib.request
import standin

server = standin.serve(0)                      # 0 means: any free port
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_address[1]}/v1/chat/completions"
facts = "Your order left the warehouse on Monday and will arrive on Thursday before noon."
ask = {"messages": [{"role": "system", "content": facts}, {"role": "user", "content": "When does my order arrive?"}]}

def call(stream):
    start = time.time()
    request = urllib.request.Request(url, json.dumps(ask | {"stream": stream}).encode())
    first = None
    with urllib.request.urlopen(request) as answer:
        for line in answer:
            if line.strip():
                first = first or time.time() - start
    return first, time.time() - start

for stream in [False, True]:
    first, total = call(stream)
    print(f"stream={stream!s:<5}  something visible after {first * 1000:3.0f} ms, complete after {total * 1000:3.0f} ms")
```

The total is about the same. The wait before anything is visible is much shorter. The speeds of the stand-in are invented; the difference between the two ways is real.

## The price: you speak before you have thought

```sketch w=600 h=180 alt="Above: the complete answer goes through a check and then to the user. Below: the pieces go to the user at once, and the check comes too late."
text(10,36,'whole answer',{size:18}); box(130,14,120,40,'answer',{c:'heap',fill:'heap',tc:'ink'}); arrow([254,34],[296,34]); box(300,14,100,40,'check',{c:'ok',fill:'ok',tc:'ink'}); arrow([404,34],[446,34]); text(456,40,'user',{size:20}); text(10,116,'streamed',{size:18}); for(let i=0;i<4;i++) box(130+i*42,96,36,34,'',{c:'heap',fill:'heap'}); arrow([302,113],[446,113]); text(456,120,'user',{size:20}); text(130,160,'a check of the whole answer comes too late here',{size:18,c:'mut'})
```

If the answer is shown while it grows, you cannot take back the first half after you have read the second. Ways to deal with it:

- **Check the input**, not the output, before you start.
- **Check sentence by sentence.** Hold back each sentence until it is complete and passed. It costs a little delay.
- **Do not stream** what a program will act on: an amount, an address, a diagnosis.
- **Stream the progress** instead of the answer: "Looking up your order ... reading the delivery rules ...". For agents this is often the best choice.

```python run type
import re

def sentences(pieces, forbidden):
    """Pass on complete sentences only, and stop at the first bad one."""
    buffer = ""
    for piece in pieces:
        buffer += piece
        while (m := re.search(r"[.!?]\s", buffer + " ")) and len(buffer) >= m.end() - 1:
            sentence, buffer = buffer[:m.end()].strip(), buffer[m.end():]
            if any(word in sentence for word in forbidden):
                yield "[A colleague will continue.]"
                return
            yield sentence

pieces = ["Your or", "der is late", ". We pay ", "you 500 ", "rupees. ", "Bye."]
for s in sentences(pieces, forbidden=["rupees"]):
    print("->", s)
```

::: predict The user closes the window in the middle of a long answer. What should the server do?
---
Stop the generation. Otherwise the model writes on for nobody, and you pay for it and occupy a place. Many systems forget this. So pass the end of the connection on, all the way to the model server.
:::

::: exercise What should this product stream?
(a) A chat that explains physics. (b) A program that writes invoices. (c) An agent that needs four minutes to compare insurance offers.
---
(a) The text. (b) Nothing: show the finished and checked invoice. (c) The steps: "3 of 8 offers read", and then the finished comparison.
:::

::: quiz What does streaming improve?
- [ ] The total time
- [ ] The cost
- [x] The time until the user sees something
---
It is a change in how it feels, and that is worth a lot. It does not make the model faster.
:::

::: recap
- Streaming passes on each piece as soon as it exists.
- It shortens the silence, not the work.
- What has been shown cannot be checked any more.
- Stream progress for long tasks, and stop when the user leaves.
:::
