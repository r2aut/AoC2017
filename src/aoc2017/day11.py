"""Day 11: Hex Ed."""

from copy import copy
from dataclasses import dataclass
from pathlib import Path

from rich.console import Console

from aoc2017.common import P1, P2, stopwatch


@dataclass
class Hexagon:
    """Implementation of point in a hexagon grid.

    https://habr.com/ru/articles/319644/
    https://www.redblobgames.com/grids/hexagons/

    flat-top orientation and cube coorditates
    """

    x: int = 0  # x axis in east direction
    y: int = 0  # y axis in north-west direction
    z: int = 0  # z axis in south-west direction

    def move(self, direction: str) -> None:
        match direction:
            case "n":
                self.y += 1
                self.z -= 1
            case "ne":
                self.x += 1
                self.z -= 1
            case "se":
                self.x += 1
                self.y -= 1
            case "s":
                self.z += 1
                self.y -= 1
            case "sw":
                self.z += 1
                self.x -= 1
            case "nw":
                self.y += 1
                self.x -= 1
            case _:
                mess = f"Wrong command {direction} in the input file"
                raise ValueError(mess)

    def distance(self, other: Hexagon) -> int:
        """Manhattan distance between two hexagens."""
        return (abs(self.x - other.x) + abs(self.y - other.y) + abs(self.z - other.z)) // 2


def folow_track(h: Hexagon, track: list[str]) -> tuple[Hexagon, Hexagon]:
    """Find final and furthest hexagons."""
    current_hex = copy(h)
    pos: list[Hexagon] = []
    for c in track:
        current_hex.move(c)
        pos.append(copy(current_hex))

    furthest_hex = max(pos, key=lambda h: h.distance(Hexagon()))
    return current_hex, furthest_hex


@stopwatch
def parts(h: Hexagon) -> int:
    return h.distance(Hexagon())


@stopwatch
def main() -> None:
    file_name = "puzzles/day11.txt"
    with Path(file_name).open(encoding="utf-8") as file:
        track = file.readline().strip().split(",")
        h = Hexagon()
        h1, hf = folow_track(h, track)
        res_1 = parts(h1)
        res_2 = parts(hf)
        con = Console()
        con.print(f"{P1} = [green]{res_1}[/green]")
        con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
