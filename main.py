#!/usr/bin/env python3
"""AI Boss one-line entry for make.fun (<=200 chars).

Blind-test winner 4:0, 110 chars: debug endpoint, raccoon,
security listing a new hire.
"""
import os

ENTRY = (
    "Overseer Vault-3, I left a debug endpoint open 26 hours, a raccoon "
    "found it, and security listed a 'new hire.'"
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
