"""Unit tests for the Day 7 implementation.

The tests exercise both parts using the example input from the problem
description. The expected answers are:

* Part 1 - root program name ``tknk``
* Part 2 - corrected weight of the unbalanced program, which should be ``60``.

The tests use :class:`io.StringIO` so no external files are required.  They
also import the public API from :mod:`src.aoc2017.day07` to keep the test
isolated from implementation details.
"""

# ruff: noqa: S101, PLR2004

from __future__ import annotations

import io

from src.aoc2017.day07 import part_one, part_two

EXAMPLE_INPUT = """
pbga (66)
xhth (57)
ebii (61)
havc (66)
ktlj (57)
fwft (72) -> ktlj, cntj, xhth
qoyq (66)
padx (45) -> pbga, havc, qoyq
tknk (41) -> ugml, padx, fwft
jptl (61)
ugml (68) -> gyxo, ebii, jptl
gyxo (61)
cntj (57)
"""


def test_part_one_example() -> None:
    """The root program of the example tower is ``tknk``."""
    f = io.StringIO(EXAMPLE_INPUT.strip())
    assert part_one(f) == "tknk"


def test_part_two_example() -> None:
    """The unbalanced program should be corrected to weight ``60``."""
    f = io.StringIO(EXAMPLE_INPUT.strip())
    assert part_two(f) == 60
