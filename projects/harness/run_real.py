"""Run the harness with a real model server. Use a folder without anything valuable in it."""
import argparse, os, pathlib
from harness import Harness, http_model, shop_check

p = argparse.ArgumentParser()
p.add_argument("--url", required=True); p.add_argument("--model", required=True); p.add_argument("--folder", required=True)
p.add_argument("--steps", type=int, default=25); p.add_argument("task")
a = p.parse_args()
folder = pathlib.Path(a.folder); folder.mkdir(exist_ok=True)
if not (folder / "shop.py").exists():
    (folder / "shop.py").write_text("def price(n, each):\n    return n * each if n < 10 else n * each * 0.9\n")
h = Harness(folder, http_model(a.url, a.model, os.environ.get("MODEL_KEY", "")), shop_check, a.steps)
print(h.run(a.task))
print(f"{len(h.events)} events in {h.log}")
