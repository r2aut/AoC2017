"""Day 16: Permutation Promenade."""

from collections import deque
from pathlib import Path
from typing import TYPE_CHECKING

from rich.console import Console

from aoc2017.common import P1, P2, stopwatch

if TYPE_CHECKING:
    from io import TextIOBase


class DanceClub:
    """DanceClub implements the behaviour of dancing programs."""

    def __init__(self, number: int = 16) -> None:
        self.dancers: deque[str] = deque()
        for i in range(number):
            self.dancers.append(chr(ord("a") + i))

    def __str__(self) -> str:
        return "".join(self.dancers)

    def __repr__(self) -> str:
        return repr(self.dancers)

    def spin(self, number: int) -> None:
        """Dance move - move from the end to the front."""
        for _ in range(number):
            d = self.dancers.pop()
            self.dancers.appendleft(d)

    def exchange(self, pos_a: int, pos_b: int) -> None:
        """Dance move - swap dancers at pos_a and pos_b."""
        self.dancers[pos_a], self.dancers[pos_b] = self.dancers[pos_b], self.dancers[pos_a]

    def partner(self, name_a: str, name_b: str) -> None:
        """Dance move - swap dancers with names name_a and name_b."""
        pos_a = self.dancers.index(name_a)
        pos_b = self.dancers.index(name_b)
        self.exchange(pos_a, pos_b)

    def dance_move(self, element: str) -> None:
        """General dance move - it selects specific move."""
        match element[0]:
            case "s":
                self.spin(int(element[1:]))
            case "x":
                pos_a, pos_b = element[1:].split("/")
                self.exchange(int(pos_a), int(pos_b))
            case "p":
                name_a, name_b = element[1:].split("/")
                self.partner(name_a, name_b)


def process_dance_program(dancers: DanceClub, prog: list) -> None:
    """Dance the whole programm once."""
    for com in prog:
        dancers.dance_move(com)


def process_dance_program_until_repetition(dancers: DanceClub, prog: list) -> int:
    """Dance the program several times until dancer position repeats."""
    counter = 0
    start = str(dancers)
    while True:
        process_dance_program(dancers, prog)
        counter += 1
        if str(dancers) == start:
            break
    return counter


def read_dance_program(file: TextIOBase) -> list:
    """Read the dance program from file."""
    return file.readline().split(",")


@stopwatch
def main() -> None:

    con = Console()
    dance_club = DanceClub()

    file_name = "puzzles/day16.txt"
    with Path(file_name).open(encoding="utf-8") as file:
        prog = read_dance_program(file)

    process_dance_program(dance_club, prog)
    res_1 = f"{dance_club}"

    period = process_dance_program_until_repetition(dance_club, prog)
    dance_number = 1000000000
    needed_dances = (dance_number - 1) % period
    for _ in range(needed_dances):
        process_dance_program(dance_club, prog)
    res_2 = f"{dance_club}"

    con.print(f"{P1} = [green]{res_1}[/green]")
    con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
