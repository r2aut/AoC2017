"""Day 17: Spinlock"""

from src.day17 import Spinlock


def test_day17():
    puzzle = 3

    sl = Spinlock(puzzle)
    sl.make_steps(2017)  # 2017 item is the last in the buffer
    assert sl[0] == 638
