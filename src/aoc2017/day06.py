"""Day 6: Memory Reallocation."""

from copy import deepcopy
from pathlib import Path
from typing import TYPE_CHECKING

from rich.console import Console

from aoc2017.common import P1, P2

if TYPE_CHECKING:
    from io import TextIOBase


class Banks:
    def __init__(self, banks: list[int]) -> None:
        self.banks: list[int] = banks
        self.memo: dict[tuple, int] = {}
        self.counter: int = 0

    def was_previously(self) -> bool:
        return tuple(self.banks) in self.memo

    def get_prev_counter(self) -> int | None:
        return self.memo.get(tuple(self.banks), None)

    def redistribute(self) -> None:
        max_item = max(self.banks)
        max_idx = self.banks.index(max_item)
        self.banks[max_idx] = 0
        idx = (max_idx + 1) % len(self.banks)
        for _ in range(max_item):
            self.banks[idx] += 1
            idx = (idx + 1) % len(self.banks)
        self.counter += 1


def part_one(banks: Banks) -> int:
    banks = deepcopy(banks)
    banks.memo[tuple(banks.banks)] = banks.counter
    while True:
        banks.redistribute()
        if banks.was_previously():
            break
        banks.memo[tuple(banks.banks)] = banks.counter
    return banks.counter


def part_two(banks: Banks) -> int:
    banks = deepcopy(banks)
    banks.memo[tuple(banks.banks)] = banks.counter
    while True:
        banks.redistribute()
        if banks.was_previously():
            break
        banks.memo[tuple(banks.banks)] = banks.counter
    steps = banks.get_prev_counter()
    if steps is None:
        mess = "Переменная не должна быть None"
        raise TypeError(mess)
    return banks.counter - steps


def read_banks(file: TextIOBase) -> Banks:
    line = file.readline()
    return Banks([int(ll) for ll in line.split()])


def main() -> None:
    file_name = r"puzzles/day06.txt"
    with Path(file_name).open(encoding="utf-8") as file:
        banks = read_banks(file)

        res_1 = part_one(banks)
        res_2 = part_two(banks)

        con = Console()
        con.print(f"{P1} = [green]{res_1}[/green]")
        con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
