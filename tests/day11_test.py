"""Day 11: Hex Ed"""

from src.day11 import Hexagon, folow_track

TEST1 = str("ne,ne,ne").split(",")
TEST2 = str("ne,ne,sw,sw").split(",")
TEST3 = str("ne,ne,s,s").split(",")
TEST4 = str("se,sw,se,sw,sw").split(",")


def test_part1():
    assert folow_track(Hexagon(), TEST1)[0].distance(Hexagon()) == 3
    assert folow_track(Hexagon(), TEST2)[0].distance(Hexagon()) == 0
    assert folow_track(Hexagon(), TEST3)[0].distance(Hexagon()) == 2
    assert folow_track(Hexagon(), TEST4)[0].distance(Hexagon()) == 3
