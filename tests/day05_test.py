"""Day 5: A Maze of Twisty Trampolines, All Alike"""

from io import StringIO
import pytest

from src.day05 import read_proc, part_1, part_2

TEST_DATA = """0
3
0
1
-3
"""


@pytest.fixture(name="data")
def test_read_data():
    with StringIO(TEST_DATA) as file:
        data = read_proc(file)
        return data


def test_part_1(data):
    assert part_1(data) == 5


def test_part_2(data):
    assert part_2(data) == 10
