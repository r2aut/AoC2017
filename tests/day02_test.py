"""Day 2: Corruption Checksum"""

from io import StringIO
import pytest
from src.day02 import Data, calc_part_1, calc_part_2, get_data


@pytest.fixture(name="data1")
def fix_data_1() -> Data:
    test_data_1 = """5 1 9 5
7 5 3
2 4 6 8
"""
    with StringIO(test_data_1) as file:
        return get_data(file)


@pytest.fixture(name="data2")
def fix_data_2() -> Data:
    test_data_2 = """5 9 2 8
9 4 7 3
3 8 6 5
"""
    with StringIO(test_data_2) as file:
        return get_data(file)


def test_part_1(data1):
    assert calc_part_1(data1) == 18


def test_part_2(data2):
    assert calc_part_2(data2) == 9
