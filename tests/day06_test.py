"""Day 6: Memory Reallocation."""

# ruff: noqa: S101, ANN201, PLR2004

from io import StringIO

import pytest

from aoc2017.day06 import Banks, part_one, part_two, read_banks

TEST_DATA = """0	2	7	0
"""


@pytest.fixture(name="data")
def test_read_data() -> Banks:
    with StringIO(TEST_DATA) as file:
        return read_banks(file)


def test_part_one(data: Banks):
    assert part_one(data) == 5


def test_part_two(data: Banks):
    assert part_two(data) == 4
