"""Day 15: Dueling Generators."""

from pathlib import Path
from typing import TYPE_CHECKING

from rich.console import Console

from aoc2017.common import P1, P2, stopwatch

if TYPE_CHECKING:
    from io import TextIOBase

MODULO = 2147483647
FACTOR_A = 16807
FACTOR_B = 48271


class Generator:
    """Continuously generates numbers using the generation rule."""

    def __init__(self, start: int, factor: int, divisor: int = 1) -> None:
        self.value = start
        self.factor = factor
        self.divisor = divisor

    def __repr__(self) -> str:
        return f"Generator(value={self.value}, factor={self.factor}, divisor={self.divisor})"

    def next(self) -> int:
        """Generate the next value according to the generation rule."""
        while True:
            self.value = self.value * self.factor % MODULO
            if self.value % self.divisor == 0:
                return self.value


def count_matching(gen_a: Generator, gen_b: Generator, pairs: int) -> int:
    """Count pairs of generated values with equal low 16 bits."""
    count = 0
    for _ in range(pairs):
        value_a = gen_a.next()
        value_b = gen_b.next()
        if value_a & 0xFFFF == value_b & 0xFFFF:
            count += 1
    return count


def read_data(file: TextIOBase) -> tuple[int, int]:
    """Read generator start values from file."""
    values = []
    for line in file:
        if line.strip():
            values.append(int(line.strip().split()[-1]))  # noqa: PERF401
    return values[0], values[1]


@stopwatch
def main() -> None:
    with Path("puzzles/day15.txt").open(encoding="utf-8") as file:
        start_a, start_b = read_data(file)

    gen_a = Generator(start_a, FACTOR_A)
    gen_b = Generator(start_b, FACTOR_B)
    res_1 = count_matching(gen_a, gen_b, 40_000_000)

    gen_a = Generator(start_a, FACTOR_A, divisor=4)
    gen_b = Generator(start_b, FACTOR_B, divisor=8)
    res_2 = count_matching(gen_a, gen_b, 5_000_000)

    con = Console()
    con.print(f"{P1} = [green]{res_1}[/green]")
    con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
