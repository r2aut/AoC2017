"""Day 10: Knot Hash"""

from typing import List, Optional
from operator import mul
from functools import reduce


class Hasher:
    sparse_hash: list[int]
    lengths: List[int]
    curr_pos: int = 0
    skip_size: int = 0
    curr_length: int = 0
    dense_hash: Optional[list[int]]

    def __init__(self, list_len: int, lengths: List[int]):
        self.sparse_hash = list(range(list_len))
        self.lengths = lengths
        self.dense_hash = None

    def __repr__(self):
        return f"{{ lst: {repr(self.sparse_hash)}, length:{self.lengths}, pos:{self.curr_pos}, skip:{self.skip_size} }}"

    def __iter__(self):
        next_pos = self.curr_pos
        while True:
            yield self.sparse_hash[next_pos]
            next_pos += 1
            next_pos %= len(self.sparse_hash)

    def __getitem__(self, ind) -> str:
        tmp_ind = ind % len(self.sparse_hash)
        return self.sparse_hash[tmp_ind]

    def __setitem__(self, ind, value: int):
        tmp_ind = ind % len(self.sparse_hash)
        self.sparse_hash[tmp_ind] = value

    def tie(self):
        """Make one transformation of sparse hash"""
        length = self.lengths[self.curr_length]
        it = iter(self)
        tmp_reverse_lst = [ch for ch in reversed([next(it) for _ in range(length)])]
        for i in range(length):
            put_pos = (self.curr_pos + i) % len(self.sparse_hash)
            self.sparse_hash[put_pos] = tmp_reverse_lst[i]
        self.curr_pos = (self.curr_pos + length + self.skip_size) % len(self.sparse_hash)
        self.curr_length = (self.curr_length + 1) % len(self.lengths)
        self.skip_size += 1

    @staticmethod
    def reduce_hash(long_hash: list[int]) -> int:
        """Calculate hex presentation of hash"""
        res = long_hash[0]
        for i in range(1, 16):
            res ^= long_hash[i]
        return res

    def calc(self, rounds=1, dense=False):
        """Make all needed transformations of sparse hash"""
        for _ in range(rounds):
            for _ in self.lengths:
                self.tie()
        if dense:
            self.dense_hash = []
            for ind in range(16):
                res = self.reduce_hash(self.sparse_hash[ind * 16 : (ind + 1) * 16])
                self.dense_hash.append(res)
                ind += 1

    def get_sparse_hash(self) -> list[int]:
        return self.sparse_hash.copy()

    def get_dense_hash_str(self) -> Optional[str]:
        if self.dense_hash:
            return "".join([f"{i:02x}" for i in self.dense_hash])
        else:
            return None


def part_1(data):
    h = Hasher(256, data)
    h.calc()
    return reduce(mul, h.get_sparse_hash()[0:2], 1)


def part_2(b_list):
    b_list.extend([17, 31, 73, 47, 23])
    h = Hasher(256, b_list)
    h.calc(64, True)
    res = h.get_dense_hash_str()
    return res


def read_puzzle(file) -> list[int]:
    """Read puzzle as a sequence of numbers"""
    return [int(x) for x in file.readline().rstrip().split(",")]


def read_bytes(file) -> list[int]:
    """Read puzzle as a sequence of bytes"""
    return [x for x in file.readline().rstrip().bytes()]


def main():
    file_name = r"puzzles/day10.txt"
    with open(file_name, encoding="utf-8") as file:
        data = read_puzzle(file)
        res = part_1(data)
        print(f"(Part One) The result is {res}")

    with open(file_name, encoding="utf-8") as file:
        b_list = [ord(ch) for ch in file.read()]
        if b_list[len(b_list) - 1] == ord("\n"):
            b_list.pop()  # remove trailing /n
        res2 = part_2(b_list)
        print(f"(Part Two) The Knot Hash is {res2}")


if __name__ == "__main__":
    main()
