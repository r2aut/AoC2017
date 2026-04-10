"""Day 1: Inverse Captcha."""

from pathlib import Path
from typing import TYPE_CHECKING

from rich.console import Console

from aoc2017.common import P1, P2, stopwatch

if TYPE_CHECKING:
    from collections.abc import Generator, Sequence


def get_pairs_gen(seq: Sequence, dist: int = 1) -> Generator[tuple[int, int]]:
    """Get generator of pairs of digits for capture calculation."""
    for num, item in enumerate(seq):
        yield (int(item), int(seq[(num + dist) % len(seq)]))


@stopwatch
def part_one(seq: Sequence) -> int:
    """Calculate the first part of the capture."""
    return sum(a for a, b in get_pairs_gen(seq) if a == b)


@stopwatch
def part_two(seq: Sequence) -> int:
    """Calculate the second part of the capture."""
    return sum(a for a, b in get_pairs_gen(seq, len(seq) // 2) if a == b)


@stopwatch
def main() -> None:
    file_name = r"puzzles/day01.txt"
    with Path(file_name).open(encoding="utf-8") as file:
        seq = file.readline().rstrip()

    res_1 = part_one(seq)
    res_2 = part_two(seq)

    con = Console()
    con.print(f"{P1} = [green]{res_1}[/green]")
    con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
