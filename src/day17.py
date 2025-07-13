"""Day 17: Spinlock"""

from typing import Deque
from collections import deque


class Spinlock:
    def __init__(self, step) -> None:
        self.buffer: Deque[int] = deque([0])
        self.position: int = 0
        self.step_length: int = step
        self.number = 0

    def __repr__(self) -> str:
        return repr(self.buffer)

    def __getitem__(self, index) -> int:
        return self.buffer[index]

    def index(self, value):
        return self.buffer.index(value)

    def step(self):
        self.number += 1
        self.buffer.rotate(-self.step_length)  # move circular buffer backward
        self.buffer.append(self.number)  # insert it to the next position == append

    def make_steps(self, number):
        for _ in range(number):
            self.step()


def main():
    puzzle = 303

    sl = Spinlock(puzzle)
    sl.make_steps(2017)  # 2017 item is the last in the buffer
    print("(Part 1)The value after 2017 is", sl[0])

    sl = Spinlock(puzzle)
    sl.make_steps(50000000)
    print("(Part 2) The value after 0 is", sl[sl.index(0) + 1])


if __name__ == "__main__":
    main()
