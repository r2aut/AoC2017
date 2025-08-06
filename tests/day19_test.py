"""Day 19: A Series of Tubes"""

from src.day19 import Runner, Point, part_1, part_2

# pylint: disable = C0303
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
