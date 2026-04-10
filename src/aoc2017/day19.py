"""Day 19: A Series of Tubes."""

from enum import Enum
from itertools import pairwise
from pathlib import Path
from string import ascii_letters

from rich.console import Console

from aoc2017.common import P1, P2, stopwatch


class Direction(Enum):
    UP = 0
    RIGHT = 1
    DOWN = 2
    LEFT = 3

    def dir_to_left(self) -> Direction:
        return Direction((self.value - 1) % 4)

    def dir_to_right(self) -> Direction:
        return Direction((self.value + 1) % 4)


class Point:
    def __init__(self, x: int, y: int, ch: str = " ") -> None:
        self.x: int = x
        self.y: int = y
        self.ch: str = ch  # mark on blueprint

    def __repr__(self) -> str:
        return f"({self.x},{self.y}{',' + self.ch if self.ch else ''})"

    def m_distance(self, other: Point) -> int:
        """Manhaten distance between two points."""
        return abs(self.x - other.x) + abs(self.y - other.y)


class Runner:
    def __init__(self, blueprint: list[str], start: Point, direction: Direction = Direction.DOWN) -> None:
        self.blueprint: list[str] = blueprint
        self.position: Point = start
        self.direction: Direction = direction
        self.path: list = [self.position]
        self.steps = 0

    def __repr__(self) -> str:
        return str(self.position) + " " + str(self.direction)

    def __next_point(self, point: Point, direction: Direction) -> Point | None:  # noqa: PLR0911, PLR0912
        match direction:
            case Direction.UP:
                px = point.x
                py = point.y - 1
                if 0 <= py < len(self.blueprint):
                    return Point(px, py, self.blueprint[py][px])
                else:  # noqa: RET505
                    return None
            case Direction.RIGHT:
                px = point.x + 1
                py = point.y
                if self.blueprint and 0 <= px < len(self.blueprint[0]):
                    return Point(px, py, self.blueprint[py][px])
                else:  # noqa: RET505
                    return None
            case Direction.DOWN:
                px = point.x
                py = point.y + 1
                if 0 <= py < len(self.blueprint):
                    return Point(px, py, self.blueprint[py][px])
                else:  # noqa: RET505
                    return None
            case Direction.LEFT:
                px = point.x - 1
                py = point.y
                if self.blueprint and 0 <= px < len(self.blueprint[0]):
                    return Point(px, py, self.blueprint[py][px])
                else:  # noqa: RET505
                    return None
            case _:
                return None

    def run(self) -> bool:
        cur_point = self.position
        next_point = self.__next_point(self.position, self.direction)

        while next_point and next_point.ch not in ascii_letters and next_point.ch not in {"+", " "}:
            cur_point = next_point
            next_point = self.__next_point(cur_point, self.direction)

        if next_point is None or next_point.ch == " ":
            return False  # finish point
        elif next_point.ch in ascii_letters:  # noqa: RET505
            self.position = next_point
            self.path.append(next_point)
        elif next_point.ch == "+":
            self.position = next_point
            self.path.append(next_point)
            self.__turn()
        return True

    def go_the_path(self) -> None:
        while self.run():
            pass

    def __turn(self) -> None:
        next_to_the_left = self.__next_point(self.position, self.direction.dir_to_left())
        next_to_the_right = self.__next_point(self.position, self.direction.dir_to_right())
        expected_ch = "-" if self.direction in (Direction.UP, Direction.DOWN) else "|"
        if next_to_the_left and (next_to_the_left.ch == expected_ch or next_to_the_left.ch in ascii_letters):
            self.direction = self.direction.dir_to_left()
        elif next_to_the_right and (next_to_the_right.ch == expected_ch or next_to_the_right.ch in ascii_letters):
            self.direction = self.direction.dir_to_right()
        else:
            mess = "Deadend"
            raise ValueError(mess)

    def get_letters(self) -> str:
        return "".join([point.ch for point in self.path if point.ch in ascii_letters])


@stopwatch
def part_1(runner: Runner) -> str:
    while runner.run():
        pass
    return runner.get_letters()


@stopwatch
def part_2(runner: Runner) -> int:
    d_total = sum(p1.m_distance(p2) for p1, p2 in pairwise(runner.path))
    return d_total + 1


@stopwatch
def main() -> None:

    file_name = r"puzzles/day19.txt"
    with Path(file_name).open(encoding="utf-8") as file:
        blueprint = [line.strip("\n") for line in file]
    s_ind = blueprint[0].index("|")
    start = Point(s_ind, 0)
    runner = Runner(blueprint, start)

    res_1 = part_1(runner)
    res_2 = part_2(runner)

    con = Console()
    con.print(f"{P1} = [green]{res_1}[/green]")
    con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
