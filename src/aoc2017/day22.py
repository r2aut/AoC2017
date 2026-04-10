"""Day 22: Sporifica Virus."""

from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import TYPE_CHECKING

from rich.console import Console
from rich.progress import Progress

from aoc2017.common import P1, P2, stopwatch

if TYPE_CHECKING:
    from collections.abc import Iterable, Iterator


class SimpleStatus(Enum):
    CLEAN = 0
    INFECTED = 1

    def __iter__(self) -> Iterator:
        return self

    def __next__(self) -> SimpleStatus:
        next_status = (self.value + 1) % 2
        return SimpleStatus(next_status)


class ExtendedStatus(Enum):
    CLEAN = 0
    WEAKENED = 1
    INFECTED = 2
    FLAGGED = 3

    def __iter__(self) -> Iterator:
        return self

    def __next__(self) -> ExtendedStatus:
        next_status = (self.value + 1) % 4
        return ExtendedStatus(next_status)


@dataclass(frozen=True)
class Point:
    x: int
    y: int

    def __iter__(self) -> Iterator:
        yield self.x
        yield self.y


class Space1:
    def __init__(self) -> None:
        self.space: dict[Point, SimpleStatus] = {}
        self.min_x: int = 0
        self.max_x: int = 0
        self.min_y: int = 0
        self.max_y: int = 0

    def __str__(self) -> str:

        result = ""
        for y in range(self.min_y, self.max_y + 1):
            for x in range(self.min_x, self.max_x + 1):
                status = self.space.get(Point(x, y), SimpleStatus.CLEAN)
                match status:
                    case SimpleStatus.CLEAN:
                        result += "."
                    case SimpleStatus.INFECTED:
                        result += "#"
            result += "\n"
        return result

    def __repr__(self) -> str:
        return repr(self.space)

    def __getitem__(self, key: Point) -> SimpleStatus:
        return self.space.get(key, SimpleStatus.CLEAN)

    def __setitem__(self, key: Point, value: SimpleStatus) -> None:
        self.space[key] = value

        if key.x < self.min_x:
            self.min_x = key.x
        elif key.x > self.max_x:
            self.max_x = key.x

        if key.y < self.min_y:
            self.min_y = key.y
        elif key.y > self.max_y:
            self.max_y = key.y

    def __delitem__(self, key: Point) -> None:
        del self.space[key]

    def __bool__(self) -> bool:
        return bool(self.space)

    def infected_no(self) -> int:
        return len([v for v in self.space.values() if v == SimpleStatus.INFECTED])


class Space2:
    def __init__(self) -> None:
        self.space: dict[Point, ExtendedStatus] = {}
        self.min_x: int = 0
        self.max_x: int = 0
        self.min_y: int = 0
        self.max_y: int = 0

    def __str__(self) -> str:

        result = ""
        for y in range(self.min_y, self.max_y + 1):
            for x in range(self.min_x, self.max_x + 1):
                status = self.space.get(Point(x, y), ExtendedStatus.CLEAN)
                match status:
                    case ExtendedStatus.CLEAN:
                        result += "."
                    case ExtendedStatus.WEAKENED:
                        result += "W"
                    case ExtendedStatus.INFECTED:
                        result += "#"
                    case ExtendedStatus.FLAGGED:
                        result += "F"
            result += "\n"
        return result

    def __repr__(self) -> str:
        return repr(self.space)

    def __getitem__(self, key: Point) -> ExtendedStatus:
        return self.space.get(key, ExtendedStatus.CLEAN)

    def __setitem__(self, key: Point, value: ExtendedStatus) -> None:
        self.space[key] = value

        if key.x < self.min_x:
            self.min_x = key.x
        elif key.x > self.max_x:
            self.max_x = key.x

        if key.y < self.min_y:
            self.min_y = key.y
        elif key.y > self.max_y:
            self.max_y = key.y

    def __delitem__(self, key: Point) -> None:
        del self.space[key]

    def __bool__(self) -> bool:
        return bool(self.space)

    def infected_no(self) -> int:
        return len([v for v in self.space.values() if v == ExtendedStatus.INFECTED])


def read_data1(lines: Iterable) -> Space1:
    space: Space1 = Space1()
    for y, line in enumerate(lines):
        for x, ch in enumerate(line):
            if ch == "#":
                space[Point(x, y)] = SimpleStatus.INFECTED
            space.max_x = x
            space.max_y = y
    return space


def read_data2(lines: Iterable) -> Space2:
    space: Space2 = Space2()
    for y, line in enumerate(lines):
        for x, ch in enumerate(line):
            if ch == "#":
                space[Point(x, y)] = ExtendedStatus.INFECTED
            space.max_x = x
            space.max_y = y
    return space


class Direction(Enum):
    UP = 0
    RIGHT = 1
    DOWN = 2
    LEFT = 3

    def left(self) -> Direction:
        value = (self.value - 1) % 4
        return Direction(value)

    def right(self) -> Direction:
        value = (self.value + 1) % 4
        return Direction(value)


class Carrier1:
    def __init__(self, space: Space1) -> None:
        self.space = space
        self.point: Point = Point((space.max_x - space.min_x) // 2, (space.max_y - space.min_y) // 2)
        self.direction: Direction = Direction.UP
        self.counter: int = 0

    def __repr__(self) -> str:
        return f"{self.point} {self.direction.name} {self.counter}"

    def burst(self, times: int = 1) -> None:

        for _ in range(times):
            # Phase 1 (turn)
            match self.space[self.point]:
                case SimpleStatus.INFECTED:
                    self.direction = self.direction.right()
                case SimpleStatus.CLEAN:
                    self.direction = self.direction.left()

            # Phase 2 (infect)
            status = self.space[self.point]
            self.space[self.point] = next(status)
            if self.space[self.point] == SimpleStatus.INFECTED:
                self.counter += 1

            # Phase 3 (move)
            x0, y0 = self.point
            match self.direction:
                case Direction.UP:
                    self.point = Point(x0, y0 - 1)
                case Direction.RIGHT:
                    self.point = Point(x0 + 1, y0)
                case Direction.DOWN:
                    self.point = Point(x0, y0 + 1)
                case Direction.LEFT:
                    self.point = Point(x0 - 1, y0)


class Carrier2:
    def __init__(self, space: Space2) -> None:
        self.space = space
        self.point: Point = Point((space.max_x - space.min_x) // 2, (space.max_y - space.min_y) // 2)
        self.direction: Direction = Direction.UP
        self.counter: int = 0

    def __repr__(self) -> str:
        return f"{self.point} {self.direction.name} {self.counter}"

    def burst(self, times: int = 1) -> None:  # noqa: C901

        for _ in range(times):
            # Phase 1 (turn)
            match self.space[self.point]:
                case ExtendedStatus.CLEAN:
                    self.direction = self.direction.left()
                case ExtendedStatus.WEAKENED:
                    pass  # no turn
                case ExtendedStatus.INFECTED:
                    self.direction = self.direction.right()
                case ExtendedStatus.FLAGGED:  # opposit direction (double turn)
                    self.direction = self.direction.right()
                    self.direction = self.direction.right()

            # Phase 2 (infect)
            status = self.space[self.point]
            self.space[self.point] = next(status)
            if self.space[self.point] == ExtendedStatus.INFECTED:
                self.counter += 1

            # Phase 3 (move)
            x0, y0 = self.point
            match self.direction:
                case Direction.UP:
                    self.point = Point(x0, y0 - 1)
                case Direction.RIGHT:
                    self.point = Point(x0 + 1, y0)
                case Direction.DOWN:
                    self.point = Point(x0, y0 + 1)
                case Direction.LEFT:
                    self.point = Point(x0 - 1, y0)


def part_1(init_map: Iterable, progress: Progress | None = None) -> int:
    """Part 1 solution."""
    times = 10000
    if progress:
        task_id = progress.add_task("Part 1 ...", total=times)
    data = read_data1(init_map)
    car = Carrier1(data)
    for _ in range(times):
        car.burst()
        if progress:
            progress.update(task_id, advance=1)
    return car.counter


def part_2(init_map: Iterable, progress: Progress | None = None) -> int:
    """Part 2 solution."""
    times = 10000000
    if progress:
        task_id = progress.add_task("Part 2 ...", total=times)
    data = read_data2(init_map)
    car = Carrier2(data)
    for _ in range(times):
        car.burst()
        if progress:
            progress.update(task_id, advance=1)
    return car.counter


@stopwatch
def main() -> None:

    file_name = r"puzzles/day22.txt"
    progress = Progress()
    progress.start()

    with Path(file_name).open(encoding="utf-8") as file:
        res_1 = part_1(file, progress=progress)

    with Path(file_name).open(encoding="utf-8") as file:
        res_2 = part_2(file, progress=progress)

    progress.stop()

    con = Console()
    con.print(f"{P1} = [green]{res_1}[/green]")
    con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
