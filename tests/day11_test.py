"""Day 11: Hex Ed."""

# ruff: noqa: S101, ANN201, PLR2004

from aoc2017.day11 import Hexagon, folow_track

TEST1 = ["ne", "ne", "ne"]
TEST2 = ["ne", "ne", "sw", "sw"]
TEST3 = ["ne", "ne", "s", "s"]
TEST4 = ["se", "sw", "se", "sw", "sw"]


def test_day11():
    assert folow_track(Hexagon(), TEST1)[0].distance(Hexagon()) == 3
    assert folow_track(Hexagon(), TEST2)[0].distance(Hexagon()) == 0
    assert folow_track(Hexagon(), TEST3)[0].distance(Hexagon()) == 2
    assert folow_track(Hexagon(), TEST4)[0].distance(Hexagon()) == 3
