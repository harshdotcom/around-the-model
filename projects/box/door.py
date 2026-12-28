"""The only door of the box. It stands outside, as a file in the work folder, and speaks simple HTTP.

It lets through what is on the list, adds the key that the box never sees, counts, and writes everything down."""
import http.client, json, os, pathlib, socketserver, threading, time
from urllib.parse import urlsplit


class Door(socketserver.ThreadingMixIn, socketserver.UnixStreamServer):
    daemon_threads = True

    # region: rules
    def __init__(self, path, rules, keys, max_requests=100, max_bytes=100_000, connect=http.client.HTTPSConnection):
        """rules: (method, host, start of the path). keys: host -> header line. Both stay outside."""
        pathlib.Path(path).unlink(missing_ok=True)
        super().__init__(str(path), Handler); os.chmod(path, 0o666)
        self.rules, self.keys, self.connect = rules, keys, connect
        self.max_requests, self.max_bytes, self.log, self.lock = max_requests, max_bytes, [], threading.Lock()

    def refuse(self, method, url, size):
        """The reason for a no, or None."""
        u = urlsplit(url)
        if u.scheme != "https" or u.username or u.port not in (None, 443): return "only plain https addresses"
        if ".." in u.path or "%" in u.path or "\\" in u.path: return "path with strange characters"
        if not any(method == m and u.hostname == h and u.path.startswith(p) for m, h, p in self.rules): return f"{method} {u.hostname}{u.path} is not on the list"
        if size > self.max_bytes: return "too much data"
        if sum(e["ok"] for e in self.log) >= self.max_requests: return "too many requests in this run"
        return None
    # endregion

    def start(self):
        threading.Thread(target=self.serve_forever, daemon=True).start(); return self


class Handler(socketserver.StreamRequestHandler):
    # region: handle
    def handle(self):
        """One request per connection: a line of JSON comes in, a line of JSON goes out."""
        door = self.server
        try: ask = json.loads(self.rfile.readline(door.max_bytes + 10_000)); method, url, body = ask["method"], ask["url"], ask.get("body") or ""
        except (ValueError, KeyError, TypeError): return self.answer(400, "not understood")
        with door.lock:
            no = door.refuse(method, url, len(body))
            door.log.append({"time": round(time.time()), "method": method, "url": url[:200], "bytes": len(body), "ok": no is None, "why": no})
        if no: return self.answer(403, no)
        u = urlsplit(url); head = {"Host": u.hostname}
        if u.hostname in door.keys: name, value = door.keys[u.hostname]; head[name] = value        # only now, and only here
        try:
            c = door.connect(u.hostname, timeout=20)
            c.request(method, u.path + (f"?{u.query}" if u.query else ""), body.encode() or None, head)
            r = c.getresponse(); text = r.read(200_000).decode(errors="replace"); c.close()
        except OSError as e: return self.answer(502, f"not reachable: {e}")
        for _, secret in door.keys.values(): text = text.replace(secret, "[key removed]")               # if a server sends it back
        self.answer(r.status, text)                                                                     # redirects are NOT followed
    # endregion

    def answer(self, status, text):
        self.wfile.write(json.dumps({"status": status, "text": text}).encode() + b"\n")


# region: inside
CLIENT = '''import json, socket
def fetch(url, method="GET", body=""):
    s = socket.socket(socket.AF_UNIX); s.connect("/work/door")
    s.sendall(json.dumps({"method": method, "url": url, "body": body}).encode() + b"\\n")
    return json.loads(s.makefile().readline())
'''
# endregion
