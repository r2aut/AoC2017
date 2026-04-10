"""Day 22: Sporifica Virus."""

# ruff: noqa: S101, ANN201, PLR2004

from aoc2017.day22 import part_1, part_2

TEST_DATA = """..#
#..
...
"""


def test_part1():
    assert part_1(TEST_DATA.split("\n")) == 5587
    assert part_2(TEST_DATA.split("\n")) == 2511944
