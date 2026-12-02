#!/usr/bin/env python3
"""Apakah semua air sama? — make.fun one-liner entry.

Writes a single witty Indonesian one-line answer to /output/entry.txt.
Fully deterministic: fixed string, no randomness, no network, no input.
"""

LINE = (
    "Tidak \u2014 semua air H\u2082O, tapi hujan jatuh gratis, "
    "air mineral Rp5 ribu, air mata tak ternilai: "
    "sama zatnya, beda nasibnya."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space. Fail loudly instead of shipping an invalid entry.
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate needs 1-140"
assert LINE.strip(), "line must not be only white space"
assert "\n" not in LINE, "entry must be a single line"


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
