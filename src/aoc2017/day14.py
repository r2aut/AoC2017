"""Day 14: Disk Defragmentation."""

from collections import Counter, deque
from functools import reduce
from itertools import batched
from operator import xor

import networkx as nx
from rich.console import Console

from aoc2017.common import P1, P2, stopwatch


class Hasher:
    def __init__(self, size: int, lengths: str) -> None:
        self.numbers: deque[int] = deque(range(size))
        self.cur_pos = 0
        self.skip_size = 0
        if isinstance(lengths, str):
            self.lengths = [ord(ll) for ll in lengths]
        else:
            self.lengths = lengths
        self.lengths.extend([17, 31, 73, 47, 23])

    def __repr__(self) -> str:
        return f" cur_pos={self.cur_pos} skip_size={self.skip_size!r} lengths={self.lengths!r} {self.numbers!r}"

    def tie_once(self, length: int) -> None:

        # Lengths larger than the size of the list are invalid.
        if length > len(self.numbers):
            mess = "Lengths larger than the size of the list are invalid"
            raise ValueError(mess)

        # Reverse the order of that length of elements in the list, starting with the element at the current position.
        self.numbers.rotate(-self.cur_pos)
        for i in range(length // 2):
            self.numbers[i], self.numbers[length - i - 1] = self.numbers[length - i - 1], self.numbers[i]
        self.numbers.rotate(self.cur_pos)

        # Move the current position forward by that length plus the skip size.
        self.cur_pos += length + self.skip_size
        self.cur_pos %= len(self.numbers)

        # Increase the skip size by one.
        self.skip_size += 1

    def tie_round(self) -> None:
        for length in self.lengths:
            self.tie_once(length)

    def tie_all(self) -> None:
        for _ in range(64):
            self.tie_round()

    def dence_hash(self) -> str:
        blocks = batched(self.numbers, 16, strict=True)
        items = [reduce(xor, block, 0) for block in blocks]
        return "".join([f"{i:02x}" for i in items])

    def dence_hash_bin(self) -> str:
        blocks = batched(self.numbers, 16, strict=True)
        items = [reduce(xor, block, 0) for block in blocks]
        return "".join([f"{i:08b}" for i in items])


def calc_hash(input_str: str) -> str:
    h = Hasher(256, input_str)
    h.tie_all()
    return h.dence_hash_bin()


def get_disk_map(key_str: str) -> list[str]:
    result_map: list[str] = []
    for i in range(128):
        word = key_str + "-" + str(i)
        word_hash = calc_hash(word)
        result_map.append(word_hash)
    return result_map


@stopwatch
def part_1(disk_map: list[str]) -> int:
    c: Counter = Counter()
    for line in disk_map:
        c.update(line)
    return c["1"]


@stopwatch
def part_2(disk_map: list[str]) -> int:

    # collect occupied nodes from disk map
    occupied_nodes = []
    for r, line in enumerate(disk_map):
        for n, ch in enumerate(line):
            if ch == "1":
                occupied_nodes.append(((r, n), {"occupied": True}))

    # create 2 dimentional grid
    g = nx.grid_2d_graph(128, 128)

    # update grid with data about occupied nodes
    g.add_nodes_from(occupied_nodes)

    # collect empty nodes for deletion
    empty_nodes = [n for n, data in g.nodes(data=True) if data.get("occupied") is not True]

    # delete empty nodes
    g.remove_nodes_from(empty_nodes)

    # return number of regions
    return nx.number_connected_components(g)


@stopwatch
def main() -> None:

    key_word = "ffayrhll"
    disk_map = get_disk_map(key_word)

    res_1 = part_1(disk_map)
    res_2 = part_2(disk_map)
    con = Console()
    con.print(f"{P1} = [green]{res_1}[/green]")
    con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
