"""Day 24: Electromagnetic Moat."""

from copy import copy
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

from rich.console import Console

from aoc2017.common import P1, P2, stopwatch

if TYPE_CHECKING:
    from collections.abc import Iterable

type Port = int


@dataclass
class Component:
    """Component of the bridge."""

    side1: Port
    side2: Port
    side1_used: bool = False
    side2_used: bool = False

    def __eq__(self, value: object) -> bool:
        if isinstance(value, Component):
            return (self.side1, self.side2, self.side1_used, self.side2_used) == (value.side1, value.side2, value.side1_used, value.side2_used)
        return False

    def __hash__(self) -> int:
        return hash((self.side1, self.side2, self.side1_used, self.side2_used))

    def __repr__(self) -> str:
        return f"{self.side1}/{self.side2}"

    def strength(self) -> int:
        return self.side1 + self.side2

    def try_connect_port(self, port: Port) -> bool:
        """Try to connect component."""
        if self.side1 == port and not self.side1_used:
            self.side1_used = True
            return True
        if self.side2 == port and not self.side2_used:
            self.side2_used = True
            return True
        return False

    def disconnect_port(self) -> None:
        if self.side1_used:
            self.side1_used = False
        elif self.side2_used:
            self.side2_used = False
        else:
            raise ValueError

    def get_free_port(self) -> Port:
        """Get any free port on the component."""
        if not self.side1_used:
            return self.side1
        if not self.side2_used:
            return self.side2
        raise ValueError


def backtrack(components: list[Component], prev: Port, used: list[Component], result: list[list[Component]]) -> None:
    """Backtrack all components to find all possible bridges."""
    unused = set(components) - set(used)
    for c in unused:
        if c.try_connect_port(prev):
            used.append(c)
            result.append(copy(used))  # needs copy
            prev = c.get_free_port()
            backtrack(components, copy(prev), used, result)
            c.disconnect_port()
            used.pop()
            prev = used[-1].get_free_port() if used else 0


def read_components(file: Iterable) -> list[Component]:
    """Read all components from file."""
    result: list[Component] = []
    for line in file:
        port1, port2 = line.strip().split("/")
        comp = Component(int(port1), int(port2))
        result.append(comp)
    return result


@stopwatch
def make_all_bridges(components: list[Component]) -> list[list[Component]]:
    """Find all possible briges."""
    result: list[list[Component]] = []
    used: list[Component] = []
    backtrack(components, 0, used, result)
    return result


def part_one(bridges: list[list[Component]]) -> int:
    return max(sum(comp.strength() for comp in r) for r in bridges)


def part_two(bridges: list[list[Component]]) -> int:
    strength_and_lehgth = [(sum(comp.strength() for comp in r), len(r)) for r in bridges]
    max_len = max(strength_and_lehgth, key=lambda item: item[1])
    return max(item[0] for item in strength_and_lehgth if item[1] == max_len[1])


def main() -> None:
    path = "puzzles/day24.txt"
    with Path(path).open(encoding="utf-8") as file:
        components = read_components(file)
        bridges = make_all_bridges(components)
        res_1 = part_one(bridges)
        res_2 = part_two(bridges)

        con = Console()
        con.print(f"{P1} = [green]{res_1}[/green]")
        con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
