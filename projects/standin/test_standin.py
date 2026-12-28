import threading, unittest
import ask, standin


class Standin(unittest.TestCase):
    def setUp(self):
        self.server = standin.serve(0)
        ask.URL = f"http://127.0.0.1:{self.server.server_address[1]}/v1"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def tearDown(self):
        self.server.shutdown(); self.server.server_close()

    def test_finds_the_sentence(self):
        r = ask.ask([{"role": "system", "content": "We open at 9. Parking is free."}, {"role": "user", "content": "Is parking free?"}])
        self.assertEqual(r["choices"][0]["message"]["content"], "Parking is free.")
        self.assertEqual(r["usage"]["completion_tokens"], 3)

    def test_says_when_it_does_not_know(self):
        r = ask.ask([{"role": "system", "content": "We open at 9."}, {"role": "user", "content": "Who painted this?"}])
        self.assertEqual(r["choices"][0]["message"]["content"], "I do not know.")


if __name__ == "__main__":
    unittest.main()
