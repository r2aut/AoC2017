"""Day 19: A Series of Tubes."""

# ruff: noqa: S101, ANN201, PLR2004, W291
# pylint: disable = C0303

from aoc2017.day19 import Point, Runner, part_1, part_2

TEST_DATA = """     |          
     |  +--+    
     A  |  C    
 F---|----E|--+ 
     |  |  |  D 
     +B-+  +--+ 
"""


def test_day19():
    blueprint = [line for line in TEST_DATA.split("\n") if line]
    s_ind = blueprint[0].index("|")
    start = Point(s_ind, 0)
    runner = Runner(blueprint, start)
    assert part_1(runner) == "ABCDEF"
    assert part_2(runner) == 38
