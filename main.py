# SPDX-License-Identifier: MIT
"""Write the one-line excuse entry to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")
TEXT = "No. My whole test run tonight was one command before the push: pytest --version."
# ponytail: single literal line; edit here only, test pins the gate.
# sharpened: colon break keeps the command token last and unprimed.


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(TEXT, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
