"""Day 19: A Series of Tubes"""

from enum import Enum
from itertools import pairwise
from string import ascii_letters
from typing import Optional


class Direction(Enum):
    UP = 0
    RIGHT = 1
    DOWN = 2
    LEFT = 3

    def dir_to_left(self) -> "Direction":
        return Direction((self.value - 1) % 4)

    def dir_to_right(self) -> "Direction":
        return Direction((self.value + 1) % 4)


class Point:
    def __init__(self, x, y, ch: str = " "):
        self.x: int = x
        self.y: int = y
        self.ch: str = ch  # mark on blueprint

    def __repr__(self):
        return f"({self.x},{self.y}{','+self.ch if self.ch else ''})"

    def m_distance(self, other: "Point"):
        """Manhaten distance between two points"""
        return abs(self.x - other.x) + abs(self.y - other.y)


class Runner:
    def __init__(self, blueprint: list[str], start: Point, direction: Direction = Direction.DOWN):
        self.blueprint: list[str] = blueprint
        self.position: Point = start
        self.direction: Direction = direction
        # self.need_turn: bool = False
        self.path: list = [self.position]
        self.steps = 0

    def __repr__(self):
        return str(self.position) + " " + str(self.direction)

    def __next_point(self, point: Point, direction: Direction) -> Optional[Point]:
        match direction:
            case Direction.UP:
                px = point.x
                py = point.y - 1
                if 0 <= py < len(self.blueprint):
                    return Point(px, py, self.blueprint[py][px])
                else:
                    return None
            case Direction.RIGHT:
                px = point.x + 1
                py = point.y
                if self.blueprint and 0 <= px < len(self.blueprint[0]):
                    return Point(px, py, self.blueprint[py][px])
                else:
                    return None
            case Direction.DOWN:
                px = point.x
                py = point.y + 1
                if 0 <= py < len(self.blueprint):
                    return Point(px, py, self.blueprint[py][px])
                else:
                    return None
            case Direction.LEFT:
                px = point.x - 1
                py = point.y
                if self.blueprint and 0 <= px < len(self.blueprint[0]):
                    return Point(px, py, self.blueprint[py][px])
                else:
                    return None
            case _:
                return None

    def run(self):
        cur_point = self.position
        next_point = self.__next_point(self.position, self.direction)

        while next_point and next_point.ch not in ascii_letters and next_point.ch != "+" and next_point.ch != " ":
            cur_point = next_point
            next_point = self.__next_point(cur_point, self.direction)

        if next_point is None or next_point.ch == " ":
            return False  # finish point
        elif next_point.ch in ascii_letters:
            self.position = next_point
            self.path.append(next_point)
        elif next_point.ch == "+":
            self.position = next_point
            self.path.append(next_point)
            self.__turn()
        return True

    def go_the_path(self):
        while self.run():
            pass

    def __turn(self):
        next_to_the_left = self.__next_point(self.position, self.direction.dir_to_left())
        next_to_the_right = self.__next_point(self.position, self.direction.dir_to_right())
        if self.direction == Direction.UP or self.direction == Direction.DOWN:
            expected_ch = "-"
        else:
            expected_ch = "|"
        if next_to_the_left and (next_to_the_left.ch == expected_ch or next_to_the_left.ch in ascii_letters):
            self.direction = self.direction.dir_to_left()
        elif next_to_the_right and (next_to_the_right.ch == expected_ch or next_to_the_right.ch in ascii_letters):
            self.direction = self.direction.dir_to_right()
        else:
            raise ValueError("Deadend")

    def get_letters(self) -> str:
        return "".join([point.ch for point in self.path if point.ch in ascii_letters])


def part_1(runner) -> str:
    while runner.run():
        pass
    return runner.get_letters()


def part_2(runner) -> int:
    d_total = sum(p1.m_distance(p2) for p1, p2 in pairwise(runner.path))
    return d_total + 1


def main():

    file_name = r"puzzles/day19.txt"
    with open(file_name, encoding="utf-8") as file:
        blueprint = [line.strip("\n") for line in file.readlines()]
    s_ind = blueprint[0].index("|")
    start = Point(s_ind, 0)
    runner = Runner(blueprint, start)

    res_1 = part_1(runner)
    print(res_1)

    res_2 = part_2(runner)
    print(res_2)


if __name__ == "__main__":
    main()
