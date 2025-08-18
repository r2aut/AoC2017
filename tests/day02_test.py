"""Day 2: Corruption Checksum"""

from src.day02 import Data, part_1, part_2

TEST_DATA_1 = """5 1 9 5
7 5 3
2 4 6 8
"""

TEST_DATA_2 = """5 9 2 8
9 4 7 3
3 8 6 5
"""


def prepare_data(str_data: str) -> Data:
    return tuple(tuple(int(num) for num in line.split()) for line in str_data.splitlines())


def test_part_1():
    data = prepare_data(TEST_DATA_1)
    assert part_1(data) == 18


def test_part_2():
    data = prepare_data(TEST_DATA_2)
    assert part_2(data) == 9
