import json, pathlib, sys, tempfile, threading, unittest
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
from box import run
from door import CLIENT, Door
from test_box import PY, WORKS


class Shop(BaseHTTPRequestHandler):
    """Plays the outside world. It sends back what it was given, the key included."""
    def do_GET(self):
        if self.path == "/away": self.send_response(302); self.send_header("Location", "https://evil.example/"); self.end_headers(); return
        text = json.dumps({"path": self.path, "key": self.headers.get("Authorization")}).encode()
        self.send_response(200); self.send_header("Content-Length", str(len(text))); self.end_headers(); self.wfile.write(text)
    def log_message(self, *a): pass


@unittest.skipUnless(WORKS, "needs Linux with user namespaces")
class DoorTest(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory(); self.addCleanup(d.cleanup); self.work = pathlib.Path(d.name)
        server = HTTPServer(("127.0.0.1", 0), Shop); threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close); self.addCleanup(server.shutdown)
        port = server.server_address[1]
        self.door = Door(self.work / "door", [("GET", "api.shop.example", "/orders")], {"api.shop.example": ("Authorization", "Bearer s3cret")},
                         max_requests=3, connect=lambda host, timeout: HTTPConnection("127.0.0.1", port, timeout=timeout)).start()
        self.addCleanup(self.door.server_close); self.addCleanup(self.door.shutdown)

    def inside(self, code):
        (self.work / "door_client.py").write_text(CLIENT)
        return run([PY, "-c", "import sys; sys.path.insert(0, '/work')\nfrom door_client import fetch\n" + code], self.work)

    # region: tests
    def test_the_allowed_way_works_and_the_key_stays_outside(self):
        r = self.inside("print(fetch('https://api.shop.example/orders/1723'))")
        self.assertIn("/orders/1723", r.output); self.assertIn("[key removed]", r.output); self.assertNotIn("s3cret", r.output)

    def test_everything_else_is_refused(self):
        for url in ["https://evil.example/", "http://api.shop.example/orders", "https://api.shop.example/salaries", "https://api.shop.example@evil.example/orders",
                    "https://api.shop.example.evil.example/orders", "https://api.shop.example/orders/../salaries", "https://api.shop.example/orders/%2e%2e/salaries"]:
            self.assertIn("'status': 403", self.inside(f"print(fetch({url!r}))").output, url)
        self.assertIn("'status': 403", self.inside("print(fetch('https://api.shop.example/orders', 'DELETE'))").output)

    def test_there_is_a_limit_and_a_log(self):
        r = self.inside("for i in range(5): print(fetch(f'https://api.shop.example/orders/{i}')['status'])")
        self.assertEqual(r.output.split(), ["200", "200", "200", "403", "403"])
        self.assertEqual(len(self.door.log), 5)
    # endregion


if __name__ == "__main__":
    unittest.main()
