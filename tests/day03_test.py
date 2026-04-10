"""Day 3: Spiral Memory."""

# ruff: noqa: S101, ANN201, PLR2004

import pytest

from aoc2017.day03 import Grid, part_one, part_two


@pytest.fixture(name="grid")
def test_grid() -> Grid:
    return Grid(2000)


def test_part_one(grid: Grid):
    g = grid
    assert part_one(g, 1) == 0
    assert part_one(g, 12) == 3
    assert part_one(g, 23) == 2
    assert part_one(g, 1024) == 31


def test_part_two(grid: Grid):
    g = grid
    assert part_two(g, 6) == 10
    assert part_two(g, 7) == 10
    assert part_two(g, 11) == 23
    assert part_two(g, 23) == 25
