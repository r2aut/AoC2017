"""Day 4: High-Entropy Passphrases."""

from collections import Counter
from itertools import combinations
from pathlib import Path
from typing import TYPE_CHECKING

from rich.console import Console

from aoc2017.common import P1, P2, stopwatch

if TYPE_CHECKING:
    from collections.abc import Callable

type Row = tuple[str, ...]
type Data = tuple[Row, ...]


def check_for_no_duplicates(row: Row) -> bool:
    result = True
    for a, b in combinations(row, 2):
        if a == b:
            result = False
            break
    return result


def check_for_no_anagrams(row: Row) -> bool:
    result = True
    for a, b in combinations(row, 2):
        cnt_a = Counter(a)
        cnt_b = Counter(b)
        if cnt_a == cnt_b:
            result = False
            break
    return result


@stopwatch
def calc_valid_rows(data: Data, validation_rule: Callable) -> int:
    cnt = 0
    for row in data:
        if validation_rule(row):
            cnt += 1
    return cnt


@stopwatch
def main() -> None:
    file_name = r"puzzles/day04.txt"
    with Path(file_name).open(encoding="utf-8") as file:
        data: Data = tuple(tuple(word for word in line.split()) for line in file)
        con = Console()
        res_1 = calc_valid_rows(data, check_for_no_duplicates)
        res_2 = calc_valid_rows(data, check_for_no_anagrams)
        con.print(f"{P1} = [green]{res_1}[/green]")
        con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
