"""Day 3: Spiral Memory"""

from dataclasses import dataclass
from itertools import count, pairwise


@dataclass(frozen=True)
class Position:
    x: int
    y: int

    def __repr__(self) -> str:
        return f"({self.x}, {self.y})"

    def md(self) -> int:
        """Manhattane distance to the center"""
        return abs(self.x) + abs(self.y)


@dataclass(frozen=True)
class Square:
    pos: Position
    number: int
    n_sum: int

    def __repr__(self) -> str:
        return f"{{{self.pos}, {self.number}, {self.n_sum}}}"

    def md(self) -> int:
        """Manhattane distance to the center"""
        return self.pos.md()


class Grid:
    def __init__(self, number: int) -> None:
        self.squares: dict[Position, Square] = {}
        self.numbers: dict[int, Square] = {}
        self.count = count(start=1)

        self.fill_including(number)

    def __repr__(self) -> str:
        return repr(self.squares)

    def get_item_with_number(self, number: int) -> Square:
        return self.numbers[number]

    def get_item_with_adj_neighb_sum(self, v_sum: int) -> Square:
        item_it = iter(self.squares.values())
        item = next(item_it)
        while item.n_sum <= v_sum:
            item = next(item_it)
        return item

    def append(self, pos: Position) -> None:
        if pos not in self.squares:
            number = next(self.count)
            neighbours = [nb for nb in self.get_heighbours(pos)]
            if len(neighbours) > 0:
                v_sum = sum(nb.n_sum for nb in neighbours)
            else:
                v_sum = 1
            square = Square(pos, number, v_sum)
            self.squares[pos] = square
            self.numbers[number] = square

    def get_heighbours(self, pos: Position):
        neighbours: list[Square] = []
        for x_adj in range(-1, 2):
            for y_adj in range(-1, 2):
                if x_adj != 0 or y_adj != 0:
                    p = Position(pos.x + x_adj, pos.y + y_adj)
                    if p in self.squares:
                        neighbours.append(self.squares[p])
        return neighbours

    def fill_including(self, item_number) -> None:
        poses = Grid.get_ring_poses(0)
        ring_num = 1
        while len(poses) < item_number:
            ring = Grid.get_ring_poses(ring_num)
            poses.extend(ring)
            ring_num += 1
        for pos in poses:
            self.append(pos)

    @staticmethod
    def get_ring_poses(ring_number: int):

        def sign(x):
            if x < 0:
                return -1
            elif x > 0:
                return 1
            else:
                return 0

        def get_side(start: Position, stop: Position):
            result = []
            if start.x == stop.x and start.y != stop.y:
                x = start.x
                for y in range(start.y, stop.y, sign(stop.y - start.y)):
                    result.append(Position(x, y))

            elif start.x != stop.x and start.y == stop.y:
                y = start.y
                for x in range(start.x, stop.x, sign(stop.x - start.x)):
                    result.append(Position(x, y))
            else:
                raise ValueError(f"Wrong coordinates {start} {stop}")
            return result

        assert ring_number >= 0
        poses: list = []

        if ring_number == 0:
            return [Position(0, 0)]

        corners = (
            Position(ring_number, -ring_number),
            Position(ring_number, ring_number),
            Position(-ring_number, ring_number),
            Position(-ring_number, -ring_number),
        )
        sides = list(pairwise(corners))
        sides.append((corners[-1], corners[0]))

        for side in sides:
            squares = get_side(*side)
            poses.extend(squares)

        correction = poses.pop(0)
        poses.append(correction)

        return poses


def part_1(grid: Grid, number: int) -> int:
    """Result for part 1"""
    item = grid.get_item_with_number(number)
    return item.md()


def part_2(grid: Grid, number: int) -> int:
    """Result for part 2"""
    item = grid.get_item_with_adj_neighb_sum(number)
    return item.n_sum


def main():
    file_name = r"puzzles/day03.txt"
    with open(file_name, encoding="utf-8") as file:
        number = int(file.readline().strip())
    g = Grid(number)
    res_1 = part_1(g, number)
    res_2 = part_2(g, number)

    print(f"(Part_1) {res_1} steps are required")
    print(f"(Part_2) {res_2} is the first value")


if __name__ == "__main__":
    main()
