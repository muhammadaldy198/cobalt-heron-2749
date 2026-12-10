# SPDX-License-Identifier: MIT
"""Tests for the excuse entry: gate and clean-run output."""

import unittest
from pathlib import Path

import main


def test_gate_measured():
    # ponytail: gate asserted same invocation as the clean run below.
    text = main.TEXT
    assert 1 <= len(text) <= 140
    assert text.strip()
    assert "\n" not in text
    assert text.endswith("pytest --version.")

    print(f"chars={len(text)} bytes={len(text.encode('utf-8'))} GATE PASS")


def test_clean_run_same_invocation():
    main.main()
    out = Path("/output/entry.txt").read_text(encoding="utf-8")
    assert out == main.TEXT
    assert 1 <= len(out) <= 140


if __name__ == "__main__":
    test_gate_measured()
    test_clean_run_same_invocation()
    print("PASS")
