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

    # Hardening: the entry must be a single sentence of 1-180 chars.
    text = SENTENCE.strip()
    if not text:
        print("error: sentence is empty after stripping", file=sys.stderr)
        return 1
    if len(text) > 180:
        print(
            f"error: sentence is {len(text)} chars, over the 180-char limit",
            file=sys.stderr,
        )
        return 1

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)

    # Verify the write: read back and confirm the file holds exactly
    # the sentence we intended, nothing more and nothing less.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != SENTENCE:
        print("error: entry.txt content does not match the sentence", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(SENTENCE)} chars):")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
