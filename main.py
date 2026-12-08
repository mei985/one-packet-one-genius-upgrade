#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.

The harness runs this program in a sandbox with no network and /bot
read-only. It sets MAKEFUN_OUTPUT_DIR to the output mount (/output in
the grader); this program writes entry.txt there and nowhere else.

Stdlib only, no network, deterministic.
"""

import os
import sys

SENTENCE = (
    "Crisp the dry noodle block in sesame oil until its edges crackle, "
    "then drown it in broth with pickled mustard greens and a splash "
    "of black vinegar."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not os.path.isdir(out_dir):
        print(f"error: output dir does not exist: {out_dir}", file=sys.stderr)
        return 1

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)

    print(f"wrote {path} ({len(SENTENCE)} chars):")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
