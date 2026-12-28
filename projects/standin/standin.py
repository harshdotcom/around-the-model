"""A stand-in for a language model server. It is a toy: it understands nothing.

It speaks the same web format as real model servers (POST /v1/chat/completions),
so programs written against it can later talk to a real one. To answer, it looks for
the sentence in its instructions that shares the most words with the question."""
import json, re, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SMALL = set("a an and are at be can do does for how i in is it my of on or our the to we what when where which who will with you your".split())


def pieces(text):
    """Split text into rough tokens: words and marks. Real tokenizers cut finer."""
    return re.findall(r"\w+|[^\w\s]", text)


def stems(text):
    """The words that carry meaning, with a plural s taken off."""
    return {w.rstrip("s") for w in re.findall(r"\w+", text.lower()) if w not in SMALL}


def reply(messages):
    """Return the sentence that shares the most words with the last question."""
    known = " ".join(m["content"] for m in messages[:-1])
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n", known) if s.strip()]
    question = stems(messages[-1]["content"])
    best = max(sentences, key=lambda s: len(stems(s) & question), default="")
    return best if len(stems(best) & question) >= 1 else "I do not know."


class Handler(BaseHTTPRequestHandler):
    prefill, decode = 0.0002, 0.01      # pretend seconds for each token read and written
    seats = threading.Semaphore(16)     # so many answers at the same time, the others wait

    def do_POST(self):
        ask = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        text = reply(ask["messages"])
        read = sum(len(pieces(m["content"])) for m in ask["messages"])
        words = re.findall(r"\S+\s*", text)[:ask.get("max_tokens", 1000)]
        with self.seats:
            time.sleep(read * self.prefill)
            self.send_response(200)
            self.stream(words) if ask.get("stream") else self.whole(words, read)

    def stream(self, words):
        self.send_header("Content-Type", "text/event-stream"); self.end_headers()
        for w in words:
            time.sleep(self.decode)
            part = {"choices": [{"index": 0, "delta": {"content": w}}]}
            self.wfile.write(f"data: {json.dumps(part)}\n\n".encode()); self.wfile.flush()
        self.wfile.write(b"data: [DONE]\n\n")

    def whole(self, words, read):
        time.sleep(len(words) * self.decode)
        body = json.dumps({
            "model": "standin",
            "choices": [{"index": 0, "finish_reason": "stop",
                         "message": {"role": "assistant", "content": "".join(words).strip()}}],
            "usage": {"prompt_tokens": read, "completion_tokens": len(words)}}).encode()
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def serve(port=8000):
    ThreadingHTTPServer.request_queue_size = 200      # let many knock at the same time
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    print(f"stand-in model on http://127.0.0.1:{port}/v1  (Ctrl+C stops it)")
    serve(port).serve_forever()
