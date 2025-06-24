"""Day 11: Hex Ed"""

from src.day11 import Hexagon, folow_track

TEST1 = (str("ne,ne,ne").split(","), 3)
TEST2 = (str("ne,ne,sw,sw").split(","), 0)
TEST3 = (str("ne,ne,s,s").split(","), 2)
TEST4 = (str("se,sw,se,sw,sw").split(","), 3)


def test_part1():
    assert folow_track(Hexagon(), TEST1[0])[0], TEST1[1]
    assert folow_track(Hexagon(), TEST2[0])[0], TEST2[1]
    assert folow_track(Hexagon(), TEST3[0])[0], TEST3[1]
    assert folow_track(Hexagon(), TEST4[0])[0], TEST4[1]
