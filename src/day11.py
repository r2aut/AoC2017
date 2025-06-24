"""Day 11: Hex Ed"""

from dataclasses import dataclass
from copy import copy


@dataclass
class Hexagon:
    """
    Implementation of point in a hexagon grid
    https://habr.com/ru/articles/319644/
    https://www.redblobgames.com/grids/hexagons/

    flat-top orientation and cube coorditates
    """

    x: int = 0  # x axis in east direction
    y: int = 0  # y axis in north-west direction
    z: int = 0  # z axis in south-west direction

    def move(self, direction: str):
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
                raise ValueError("Wrong command in the input file")

    def distance(self, other: "Hexagon"):
        """Manhattan distance between two hexagens"""
        return (abs(self.x - other.x) + abs(self.y - other.y) + abs(self.z - other.z)) // 2


def folow_track(h: Hexagon, track: list[str]) -> tuple[Hexagon, Hexagon]:
    """Find final and furthest hexagons"""
    current_hex = copy(h)
    pos: list[Hexagon] = []
    for c in track:
        current_hex.move(c)
        pos.append(copy(current_hex))

    furthest_hex = max(pos, key=lambda h: h.distance(Hexagon()))
    return current_hex, furthest_hex


def main():
    file_name = "puzzles/day11.txt"
    with open(file_name, encoding="utf-8") as file:
        track = file.readline().strip().split(",")
        h = Hexagon()
        h1, hf = folow_track(h, track)
        dist1 = h1.distance(Hexagon())
        print(f"(Part One) The fewest number of steps required to reach child process is {dist1}")
        dist2 = hf.distance(Hexagon())
        print(f"(Part Two) The furthest distance the child process reached is {dist2}")


if __name__ == "__main__":
    main()
