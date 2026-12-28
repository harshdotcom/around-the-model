import os, pathlib, sys, tempfile, unittest
from box import run

PY = "/usr/bin/python3"
WORKS = sys.platform == "linux" and os.path.exists(PY) and run(["/bin/true"], tempfile.gettempdir()).code == 0


@unittest.skipUnless(WORKS, "needs Linux with user namespaces")
class Box(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory(); self.addCleanup(d.cleanup); self.work = d.name

    def python(self, code, **more): return run([PY, "-c", code], self.work, **more)

    # region: tests
    def test_ordinary_work_is_possible(self):
        r = self.python("open('result.txt', 'w').write('42'); print('ok')")
        self.assertEqual((r.output, r.code), ("ok\n", 0))
        self.assertEqual(pathlib.Path(self.work, "result.txt").read_text(), "42")

    def test_the_rest_of_the_computer_is_not_there(self):
        secret = pathlib.Path(self.work).parent / f"secret-{os.getpid()}.txt"; secret.write_text("key"); self.addCleanup(secret.unlink)
        r = self.python(f"import os; print([os.path.exists(p) for p in ({str(secret)!r}, '/etc/shadow', '/root', '/home')])")
        self.assertEqual(r.output, "[False, False, False, False]\n")

    def test_programs_cannot_be_changed(self):
        self.assertIn("Read-only", self.python("open('/usr/new.txt', 'w')").output)

    def test_no_network_and_no_keys(self):
        self.assertIn("unreachable", self.python("import socket; socket.create_connection(('1.1.1.1', 53), 2)").output)
        os.environ["API_KEY"] = "secret"; self.addCleanup(os.environ.pop, "API_KEY")
        self.assertEqual(self.python("import os; print(os.environ.get('API_KEY'))").output, "None\n")
        self.assertNotIn("secret", self.python("import os\nfor n in os.listdir('/proc'):\n  if n.isdigit():\n    try: print(open(f'/proc/{n}/environ').read())\n    except OSError as e: print(e.strerror)").output)

    def test_other_processes_are_invisible(self):
        self.assertEqual(self.python("import os; print(len([p for p in os.listdir('/proc') if p.isdigit()]))").output, "2\n")

    def test_root_in_name_only(self):
        r = self.python("print(os.getuid(), [l for l in open('/proc/self/status') if l.startswith('CapEff')])\n".replace("print", "import os; print", 1))
        self.assertEqual(r.output, "0 ['CapEff:\\t0000000000000000\\n']\n")

    def test_limits(self):
        self.assertEqual(self.python("while True: pass", seconds=1).ended, "time")
        self.assertEqual(self.python("while True: print('x' * 1000)").ended, "output")
        self.assertIn("MemoryError", self.python("bytearray(900 << 20)").output)
        bomb = self.python("import os, time\nfor i in range(200):\n    if os.fork() == 0: time.sleep(5); os._exit(0)\ntime.sleep(5)")
        self.assertIn("processes, allowed are 32", bomb.output)

    def test_no_new_rooms_inside(self):
        r = self.python("import os\ntry: os.unshare(os.CLONE_NEWUSER)\nexcept OSError as e: print(e.strerror)")
        self.assertEqual(r.output, "Operation not permitted\n")
        r = self.python("import ctypes, platform\nnr = 220 if platform.machine() == 'aarch64' else 56\nprint(ctypes.CDLL(None).syscall(nr, 0x10000000 | 17, 0, 0, 0, 0))")
        self.assertEqual(r.output, "-1\n")
    # endregion


if __name__ == "__main__":
    unittest.main()
