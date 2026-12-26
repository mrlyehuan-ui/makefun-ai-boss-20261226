#!/usr/bin/env python3
"""AI Boss one-line entry for make.fun (<=200 chars).

Ten-round polish winner, 160 chars: port 8080, Mara raccoon,
managed chaos.
"""
import os

ENTRY = (
    "AI boss, I left port 8080 exposed 38 hours, costing $5; Mara, "
    "raisin-seeking raccoon, filed 2 fraudulent tickets to hide her "
    "stash—so hire me for managed chaos."
)
MAX_CHARS = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as h:
        h.write(ENTRY)
    print(ENTRY)
    assert 1 <= len(ENTRY) <= MAX_CHARS
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
