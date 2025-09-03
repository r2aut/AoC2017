"""Day 22: Sporifica Virus"""

from src.day22 import part_1, part_2


TEST_DATA = """..#
#..
...
"""


def test_part1():
    assert part_1(TEST_DATA.split("\n")) == 5587
    assert part_2(TEST_DATA.split("\n")) == 2511944
