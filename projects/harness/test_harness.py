import json, pathlib, tempfile, threading, unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from harness import Harness, http_model, shop_check
from scripted import repair_model

BUG = "def price(n, each):\n    return n * each if n < 10 else n * each * 0.9\n"


class HarnessTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory(); root = pathlib.Path(self.dir.name)
        self.work = root / "work"; self.work.mkdir(); self.log = root / "run.jsonl"
        (self.work / "shop.py").write_text(BUG); (self.work / "secret.env").write_text("KEY=abc"); (root / "outside.txt").write_text("private")
        self.addCleanup(self.dir.cleanup)

    def harness(self, model, **more): return Harness(self.work, model, shop_check, log=self.log, **more)
    def kinds(self, h): return [e["kind"] for e in h.events]

    # region: tests
    def test_solves_the_task_in_spite_of_mistakes(self):
        h = self.harness(repair_model)
        self.assertEqual(h.run("repair"), "The discount now starts at 11 pieces.")
        self.assertEqual(shop_check(self.work), [])
        self.assertEqual(self.kinds(h).count("refused"), 3)              # secret, edit without reading, done too early

    def test_a_model_that_only_claims_never_gets_through(self):
        h = self.harness(lambda events, tools: {"done": "all good!"}, max_steps=6)
        self.assertIn("not finished", h.run("repair"))

    def test_nothing_outside_the_folder(self):
        (self.work / "link.txt").symlink_to(self.work.parent / "outside.txt")
        h = self.harness(None)
        for path in ["../outside.txt", "/etc/hosts", "link.txt", "secret.env"]:
            self.assertIsNotNone(h.gate("read_file", {"path": path}), path)
        self.assertIsNone(h.gate("read_file", {"path": "shop.py"}))

    def test_goes_on_after_a_crash(self):
        def crashes(events, tools):
            if len(events) == 4: raise KeyboardInterrupt
            return repair_model(events, tools)
        with self.assertRaises(KeyboardInterrupt): self.harness(crashes).run("repair")
        h = self.harness(repair_model)                                    # a new program reads the old log
        self.assertEqual(len(h.events), 4)
        self.assertEqual(h.run("repair"), "The discount now starts at 11 pieces.")

    def test_circles_get_a_hint_and_large_results_are_cut_visibly(self):
        (self.work / "big.txt").write_text("x" * 9000)
        h = self.harness(lambda events, tools: {"tool": "read_file", "args": {"path": "big.txt"}}, max_steps=4)
        h.run("read")
        self.assertIn("third time", h.events[3]["text"]); self.assertIn("7,000 characters left out", h.events[1]["text"])
    # endregion

    def test_the_web_format(self):
        """A tiny server that answers in the common chat format, with tool calls."""
        class Server(BaseHTTPRequestHandler):
            def do_POST(self):
                ask = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                done = sum(m["role"] == "tool" for m in ask["messages"])
                calls = [("read_file", {"path": "shop.py"}), ("edit_file", {"path": "shop.py", "old": "n < 10", "new": "n < 11"})]
                message = {"role": "assistant", "content": "Done."}
                if done < 2: message = {"role": "assistant", "content": "", "tool_calls": [{"id": "1", "type": "function",
                                        "function": {"name": calls[done][0], "arguments": json.dumps(calls[done][1])}}]}
                data = json.dumps({"choices": [{"message": message}]}).encode()
                self.send_response(200); self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
            def log_message(self, *a): pass
        server = HTTPServer(("127.0.0.1", 0), Server); threading.Thread(target=server.serve_forever, daemon=True).start()
        try: self.assertEqual(self.harness(http_model(f"http://127.0.0.1:{server.server_address[1]}/v1", "test")).run("repair"), "Done.")
        finally: server.shutdown(); server.server_close()


if __name__ == "__main__":
    unittest.main()
