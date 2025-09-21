"""Day 5: A Maze of Twisty Trampolines, All Alike"""

from copy import copy
from itertools import count
from typing import override


class Processor:
    def __init__(self, program) -> None:
        self.prog: list[int] = copy(program)
        self.pos: int = 0
        self.counter = count(start=1)
        self.count = 0

    def _modify_jump(self, old_pos):
        self.prog[old_pos] += 1

    def run(self):
        while 0 <= self.pos < len(self.prog):
            old_pos = self.pos
            self.pos += self.prog[self.pos]
            self._modify_jump(old_pos)
            self.count = next(self.counter)


class Processor2(Processor):
    @override
    def _modify_jump(self, old_pos):
        if self.prog[old_pos] >= 3:
            self.prog[old_pos] -= 1
        else:
            super()._modify_jump(old_pos)


def read_proc(file):
    return [int(line) for line in file]


def part_1(prog: list[int]):
    proc1 = Processor(prog)
    proc1.run()
    return proc1.count


def part_2(prog: list[int]):
    proc2 = Processor2(prog)
    proc2.run()
    return proc2.count


def main():

    file_name = r"puzzles/day05.txt"
    with open(file_name, encoding="utf-8") as file:
        prog = read_proc(file)

    print(part_1(prog))
    print(part_2(prog))


if __name__ == "__main__":
    main()
