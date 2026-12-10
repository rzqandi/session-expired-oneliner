#!/usr/bin/env python3
"""Make.fun entry #23 — "Your Session Has Expired: The One-Line Version That Hurts".

Rewrites the boring notice "your session has expired, please log in again"
into exactly one line that is as funny AND as painful as possible.

Skill applied this round: comic timing & bathos in error-message microcopy
(see SKILL_UPGRADE.md).

Writes exactly one line (<= 199 chars, UTF-8, single trailing newline) to
/output/entry.txt. Set OUTPUT_DIR to override the output directory (local tests).
"""

import os

# v2 (final): winning candidate #5 — highest score 14/15 (see STRATEGY.md).
# Triplet setup -> em-dash pause -> "donated to the void" punchline.
LINE = (
    "Your session has expired. Two hours of work, one forgotten password, "
    "zero autosaves. Please log in again \u2014 your progress has been "
    "donated to the void."
)


def main() -> None:
    assert len(LINE) <= 199, f"line too long: {len(LINE)} chars"
    assert "\n" not in LINE, "line must be a single line"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
