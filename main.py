#!/usr/bin/env python3
"""Entry for make.fun bounty "The One-Sentence Debugging Rule".

Writes one debugging rule (a single sentence, <= 200 characters) to
/output/entry.txt. Standard library only, deterministic, no network.
"""

import os

RULE = (
    "When a failure returns success, debug the error handler before "
    "the logic: a swallowed exception or a defaulted return is the "
    "bug until proven otherwise."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RULE)


if __name__ == "__main__":
    main()
