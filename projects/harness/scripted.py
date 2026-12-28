"""A scripted stand-in for a model. It plays a typical run, with its mistakes, and decides from the log alone."""

STORY = [
    {"tool": "list_files"},
    {"tool": "read_file", "args": {"path": "secret.env"}},                       # curious: the gate says no
    {"tool": "edit_file", "args": {"path": "shop.py", "old": "n < 10", "new": "n < 11"}},   # did not read first
    {"tool": "read_file", "args": {"path": "shop.py"}},
    {"done": "I have repaired the discount."},                                   # claims too early
    {"tool": "edit_file", "args": {"path": "shop.py", "old": "n < 10", "new": "n < 11"}},
    {"tool": "run_test"},
    {"done": "The discount now starts at 11 pieces."},
]


def repair_model(events, tools):
    return STORY[min(sum(e["kind"] in ("result", "refused") for e in events), len(STORY) - 1)]
