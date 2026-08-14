"""Day 24: Electromagnetic Moat."""

# ruff: noqa: S101, ANN201, PLR2004

from io import StringIO

from aoc2017.day24 import make_all_bridges, part_one, part_two, read_components

TEST_DATA = """0/2
2/2
2/3
3/4
3/5
0/1
10/1
9/10
"""


def test_day24():
    components = read_components(StringIO(TEST_DATA))
    bridges = make_all_bridges(components)
    assert part_one(bridges) == 31
    assert part_two(bridges) == 19
