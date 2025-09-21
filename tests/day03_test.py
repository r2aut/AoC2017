"""Day 3: Spiral Memory"""

import pytest
from src.day03 import Grid, part_1, part_2


@pytest.fixture(name="grid")
def test_grid():
    return Grid(2000)


def test_part1(grid):
    g = grid
    assert part_1(g, 1) == 0
    assert part_1(g, 12) == 3
    assert part_1(g, 23) == 2
    assert part_1(g, 1024) == 31


def test_part2(grid):
    g = grid
    assert part_2(g, 6) == 10
    assert part_2(g, 7) == 10
    assert part_2(g, 11) == 23
    assert part_2(g, 23) == 25
