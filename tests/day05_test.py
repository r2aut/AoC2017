"""Day 5: A Maze of Twisty Trampolines, All Alike."""

# ruff: noqa: S101, ANN201, PLR2004

from io import StringIO

import pytest

from aoc2017.day05 import Program, part_one, part_two, read_proc

TEST_DATA = """0
3
0
1
-3
"""


@pytest.fixture(name="data")
def test_read_data():
    with StringIO(TEST_DATA) as file:
        return read_proc(file)


def test_part_one(data: Program):
    assert part_one(data) == 5


def test_part_two(data: Program):
    assert part_two(data) == 10
