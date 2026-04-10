"""Day 17: Spinlock."""

from collections import deque

from rich.console import Console

from aoc2017.common import P1, P2, stopwatch


class Spinlock:
    def __init__(self, step: int) -> None:
        self.buffer: deque[int] = deque([0])
        self.position: int = 0
        self.step_length: int = step
        self.number = 0

    def __repr__(self) -> str:
        return repr(self.buffer)

    def __getitem__(self, index: int) -> int:
        return self.buffer[index]

    def index(self, value: int) -> int:
        return self.buffer.index(value)

    def step(self) -> None:
        self.number += 1
        self.buffer.rotate(-self.step_length)  # move circular buffer backward
        self.buffer.append(self.number)  # insert it to the next position == append

    def make_steps(self, number: int) -> None:
        for _ in range(number):
            self.step()


@stopwatch
def main() -> None:
    puzzle = 303
    sl = Spinlock(puzzle)
    sl.make_steps(2017)  # 2017 item is the last in the buffer
    res_1 = sl[0]

    sl = Spinlock(puzzle)
    sl.make_steps(50000000)
    res_2 = sl[sl.index(0) + 1]

    con = Console()
    con.print(f"{P1} = [green]{res_1}[/green]")
    con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
