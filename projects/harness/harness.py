"""A small harness for an agent: loop, gate, postman, log, budget and a check before "done".

It is made for learning. It limits paths, but it is not a sandbox: run_test starts real code."""
import json, os, pathlib, re, subprocess, sys, time, urllib.request

TOOLS = [
    {"name": "list_files", "description": "Names of all files in the project.", "inputs": {}},
    {"name": "read_file", "description": "Read a file. Always read before you edit.", "inputs": {"path": "string"}},
    {"name": "edit_file", "description": "Replace the exact text `old`, which must occur once, by `new`.",
     "inputs": {"path": "string", "old": "string", "new": "string"}},
    {"name": "run_test", "description": "Check whether the task is solved.", "inputs": {}},
]


class Harness:
    def __init__(self, folder, model, check, max_steps=30, log="run.jsonl"):
        self.folder, self.model, self.check = pathlib.Path(folder).resolve(), model, check
        self.max_steps, self.log = max_steps, pathlib.Path(log)
        self.events = [json.loads(l) for l in self.log.read_text().splitlines()] if self.log.exists() else []

    # region: gate
    def safe(self, path):
        """The real place on the disk, or None if it lies outside the folder."""
        real = pathlib.Path(os.path.realpath(self.folder / path))
        return real if real.is_relative_to(self.folder) else None

    def gate(self, tool, args):
        """Decide before anything runs. Returns None for yes, or the reason for no."""
        card = next((t for t in TOOLS if t["name"] == tool), None)
        if not card: return f"there is no tool '{tool}'. There are: {', '.join(t['name'] for t in TOOLS)}"
        missing = [k for k in card["inputs"] if not isinstance(args.get(k), str)]
        if missing: return f"missing or not text: {', '.join(missing)}"
        if "path" in args:
            real = self.safe(args["path"])
            if not real: return "this path lies outside the project"
            if real.suffix in (".env", ".key", ".pem"): return "files with secrets are never read or changed"
        if tool == "edit_file" and not self.was_read(args["path"]): return "read the file first"
        return None
    # endregion

    def was_read(self, path):
        return any(e["kind"] == "result" and e["tool"] == "read_file" and e["args"]["path"] == path and e["ok"] for e in self.events)

    # region: postman
    def short(self, text, limit=2000):
        """Pass on small results whole, of large ones the beginning and the end, and say so."""
        if len(text) <= limit: return text
        n = sum(e["kind"] == "result" for e in self.events)
        file = self.log.with_name(f"{self.log.stem}-out-{n}.txt"); file.write_text(text)
        cut = len(text) - limit
        return f"{text[:limit // 2]}\n[... {cut:,} characters left out, complete in {file.name} ...]\n{text[-limit // 2:]}"
    # endregion

    def do(self, tool, args):
        if tool == "list_files":
            return "\n".join(sorted(str(p.relative_to(self.folder)) for p in self.folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts))
        if tool == "read_file":
            return self.safe(args["path"]).read_text()
        if tool == "edit_file":
            file = self.safe(args["path"]); text = file.read_text(); n = text.count(args["old"])
            if n != 1: raise ValueError(f"`old` was found {n} times, it must be exactly once")
            file.write_text(text.replace(args["old"], args["new"]))
            return f"changed: - {args['old']!r}  + {args['new']!r}"
        problems = self.check(self.folder)
        return "all checks passed" if not problems else "problems: " + "; ".join(problems)

    def write(self, kind, text, **more):
        event = {"kind": kind, "text": text, "time": round(time.time(), 2), **more}
        with self.log.open("a") as f: f.write(json.dumps(event, ensure_ascii=False) + "\n")
        self.events.append(event)

    # region: loop
    def run(self, task):
        if not self.events: self.write("task", task)                    # otherwise: go on where the log ends
        while True:
            steps = sum(e["kind"] in ("result", "refused") for e in self.events)
            if steps >= self.max_steps:
                return self.end(f"stopped after {steps} steps, the task is not finished")
            move = self.model(self.events, TOOLS)
            if "done" in move:                                           # a wish, not a fact
                problems = self.check(self.folder)
                if not problems: return self.end(move["done"])
                self.write("refused", "not done yet: " + "; ".join(problems), tool="done")
                continue
            tool, args = move.get("tool"), move.get("args") or {}
            reason = self.gate(tool, args)
            if reason:
                self.write("refused", reason, tool=tool, args=args); continue
            try: ok, text = True, self.short(self.do(tool, args))
            except (OSError, ValueError, UnicodeDecodeError) as e: ok, text = False, f"error: {e}"
            text += self.hint(tool, args, steps)
            self.write("result", text, tool=tool, args=args, ok=ok)

    def hint(self, tool, args, steps):
        same = sum(e.get("tool") == tool and e.get("args") == args for e in self.events[-6:])
        if same >= 2: return "\n[hint: the same call for the third time. Choose another way or say what is missing.]"
        if steps + 1 == int(self.max_steps * 0.8): return "\n[hint: only a few steps are left. Finish now.]"
        return ""
    # endregion

    def end(self, text):
        self.write("end", text); return text


def shop_check(folder):
    """The check for the example task. It runs in its own process, so a crash does not take the harness along."""
    test = "from shop import price; print(price(2, 100), price(10, 100), price(11, 100))"
    r = subprocess.run([sys.executable, "-B", "-c", test], cwd=folder, capture_output=True, text=True, timeout=10)
    if r.returncode: return [r.stderr.strip().splitlines()[-1]]
    return [] if r.stdout.split() == ["200", "1000", "990.0"] else [f"price for 2, 10, 11 pieces at 100: {r.stdout.strip()}, expected 200 1000 990.0"]


def http_model(url, model, key="", timeout=300):
    """Any server that speaks the common chat format with tools."""
    kinds = lambda t: {"type": "object", "properties": {k: {"type": v} for k, v in t["inputs"].items()}, "required": list(t["inputs"])}

    def ask(events, tools):
        messages = [{"role": "system", "content": "You solve the task with the tools. Read before you edit. When run_test passes, answer with one sentence."}]
        for i, e in enumerate(events):
            if e["kind"] == "task": messages.append({"role": "user", "content": e["text"]})
            elif e.get("tool") == "done": messages.append({"role": "user", "content": e["text"]})
            elif e["kind"] in ("result", "refused"):
                call = {"id": f"c{i}", "type": "function", "function": {"name": e["tool"], "arguments": json.dumps(e["args"])}}
                messages += [{"role": "assistant", "content": "", "tool_calls": [call]}, {"role": "tool", "tool_call_id": f"c{i}", "content": e["text"]}]
        body = {"model": model, "messages": messages,
                "tools": [{"type": "function", "function": {"name": t["name"], "description": t["description"], "parameters": kinds(t)}} for t in tools]}
        head = {"Content-Type": "application/json"} | ({"Authorization": f"Bearer {key}"} if key else {})
        with urllib.request.urlopen(urllib.request.Request(url.rstrip("/") + "/chat/completions", json.dumps(body).encode(), head), timeout=timeout) as r:
            message = json.load(r)["choices"][0]["message"]
        if not message.get("tool_calls"): return {"done": message.get("content") or "done"}
        f = message["tool_calls"][0]["function"]
        try: args = json.loads(f["arguments"]) if isinstance(f["arguments"], str) else f["arguments"]
        except json.JSONDecodeError: args = {}
        return {"tool": f["name"], "args": args}
    return ask
