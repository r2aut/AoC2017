"""Day 2: Corruption Checksum."""

from itertools import permutations
from pathlib import Path
from typing import TYPE_CHECKING

from rich.console import Console

from aoc2017.common import P1, P2, stopwatch

if TYPE_CHECKING:
    from collections.abc import Sequence
    from io import TextIOBase

type Data = tuple[tuple[int, ...], ...]


def get_data(file: TextIOBase) -> Data:
    return tuple(tuple(int(num) for num in line.split()) for line in file)


@stopwatch
def part_one(data: Data) -> int:
    return sum(max(row) - min(row) for row in data)


def get_evenly_divisible_pair(seq: Sequence) -> tuple[int, int] | None:
    """Get pair of items where a divides b without rest."""
    for a, b in permutations(seq, 2):
        if a % b == 0:
            return (a, b)
    return None  # no such pair


@stopwatch
def part_two(data: Data) -> int:
    pairs = [get_evenly_divisible_pair(row) for row in data]
    return sum(pair[0] // pair[1] for pair in pairs if pair is not None)


@stopwatch
def main() -> None:
    file_name = r"puzzles/day02.txt"
    with Path(file_name).open(encoding="utf-8") as file:
        data: Data = get_data(file)

        con = Console()

        res_1 = part_one(data)
        res_2 = part_two(data)

        con.print(f"{P1} = [green]{res_1}[/green]")
        con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
