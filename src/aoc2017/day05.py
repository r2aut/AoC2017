"""Day 5: A Maze of Twisty Trampolines, All Alike."""

from copy import copy
from itertools import count
from pathlib import Path
from typing import TYPE_CHECKING, override

from rich.console import Console

from aoc2017.common import P1, P2, stopwatch

if TYPE_CHECKING:
    from io import TextIOBase

type Program = list[int]


class Processor:
    def __init__(self, program: Program) -> None:
        self.prog: list[int] = copy(program)
        self.pos: int = 0
        self.counter = count(start=1)
        self.count = 0

    def _modify_jump(self, old_pos: int) -> None:
        self.prog[old_pos] += 1

    def run(self) -> None:
        while 0 <= self.pos < len(self.prog):
            old_pos = self.pos
            self.pos += self.prog[self.pos]
            self._modify_jump(old_pos)
            self.count = next(self.counter)


class Processor2(Processor):
    @override
    def _modify_jump(self, old_pos: int) -> None:
        if self.prog[old_pos] >= 3:  # noqa: PLR2004
            self.prog[old_pos] -= 1
        else:
            super()._modify_jump(old_pos)


def read_proc(file: TextIOBase) -> Program:
    return [int(line) for line in file]


@stopwatch
def part_one(prog: Program) -> int:
    proc1 = Processor(prog)
    proc1.run()
    return proc1.count


@stopwatch
def part_two(prog: Program) -> int:
    proc2 = Processor2(prog)
    proc2.run()
    return proc2.count


@stopwatch
def main() -> None:

    file_name = r"puzzles/day05.txt"
    with Path(file_name).open(encoding="utf-8") as file:
        prog = read_proc(file)

        res_1 = part_one(prog)
        res_2 = part_two(prog)

        con = Console()
        con.print(f"{P1} = [green]{res_1}[/green]")
        con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
