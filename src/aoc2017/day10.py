"""Day 10: Knot Hash."""

from functools import reduce
from operator import mul
from pathlib import Path
from typing import TYPE_CHECKING

from rich.console import Console

from aoc2017.common import P1, P2, stopwatch

if TYPE_CHECKING:
    from collections.abc import Iterator
    from io import TextIOBase


class Hasher:
    def __init__(self, list_len: int, lengths: list[int]) -> None:
        self.sparse_hash: list[int] = list(range(list_len))
        self.lengths: list[int] = lengths
        self.dense_hash: list[int] | None = None
        self.curr_pos: int = 0
        self.skip_size: int = 0
        self.curr_length: int = 0

    def __repr__(self) -> str:
        return f"{{ lst: {self.sparse_hash}, length:{self.lengths}, pos:{self.curr_pos}, skip:{self.skip_size} }}"

    def __iter__(self) -> Iterator:
        next_pos = self.curr_pos
        while True:
            yield self.sparse_hash[next_pos]
            next_pos += 1
            next_pos %= len(self.sparse_hash)

    def __getitem__(self, ind: int) -> int:
        tmp_ind = ind % len(self.sparse_hash)
        return self.sparse_hash[tmp_ind]

    def __setitem__(self, ind: int, value: int) -> None:
        tmp_ind = ind % len(self.sparse_hash)
        self.sparse_hash[tmp_ind] = value

    def tie(self) -> None:
        """Make one transformation of sparse hash."""
        length = self.lengths[self.curr_length]
        it = iter(self)
        tmp_reverse_lst = list(reversed([next(it) for _ in range(length)]))
        for i in range(length):
            put_pos = (self.curr_pos + i) % len(self.sparse_hash)
            self.sparse_hash[put_pos] = tmp_reverse_lst[i]
        self.curr_pos = (self.curr_pos + length + self.skip_size) % len(self.sparse_hash)
        self.curr_length = (self.curr_length + 1) % len(self.lengths)
        self.skip_size += 1

    @staticmethod
    def reduce_hash(long_hash: list[int]) -> int:
        """Calculate hex presentation of hash."""
        res = long_hash[0]
        for i in range(1, 16):
            res ^= long_hash[i]
        return res

    def calc(self, rounds: int = 1, dense: bool = False) -> None:  # noqa: FBT001, FBT002
        """Make all needed transformations of sparse hash."""
        for _ in range(rounds):
            for _ in self.lengths:
                self.tie()
        if dense:
            self.dense_hash = []
            for ind in range(16):
                res = self.reduce_hash(self.sparse_hash[ind * 16 : (ind + 1) * 16])
                self.dense_hash.append(res)

    def get_sparse_hash(self) -> list[int]:
        return self.sparse_hash.copy()

    def get_dense_hash_str(self) -> str | None:
        if self.dense_hash:
            return "".join([f"{i:02x}" for i in self.dense_hash])
        else:  # noqa: RET505
            return None


@stopwatch
def part_one(data: list[int]) -> int:
    h = Hasher(256, data)
    h.calc()
    return reduce(mul, h.get_sparse_hash()[0:2], 1)


@stopwatch
def part_two(b_list: list[int]) -> str | None:
    b_list.extend([17, 31, 73, 47, 23])
    h = Hasher(256, b_list)
    h.calc(64, dense=True)
    return h.get_dense_hash_str()


def read_puzzle(file: TextIOBase) -> list[int]:
    """Read puzzle as a sequence of numbers."""
    return [int(x) for x in file.readline().rstrip().split(",")]


@stopwatch
def main() -> None:
    file_name = r"puzzles/day10.txt"
    con = Console()
    with Path(file_name).open(encoding="utf-8") as file:
        data = read_puzzle(file)
        res_1 = part_one(data)
        con.print(f"{P1} = [green]{res_1}[/green]")

    with Path(file_name).open(encoding="utf-8") as file:
        b_list = [ord(ch) for ch in file.read()]
        if b_list[len(b_list) - 1] == ord("\n"):
            b_list.pop()  # remove trailing /n
        res_2 = part_two(b_list)
        con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
