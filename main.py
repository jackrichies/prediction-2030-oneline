# SPDX-License-Identifier: MIT
"""Write one funny, realistic, wholesome 2030 prediction (<=160 chars)."""

import os

LINE = (
    "In 2030, my toothbrush will email Dr. Patel when I skip flossing, "
    "so I'll floss nightly for her reply-all gold star."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
