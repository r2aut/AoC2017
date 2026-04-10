"""Day 10: Knot Hash."""

# ruff: noqa: S101, ANN201, PLR2004

from aoc2017.day10 import Hasher, mul, part_two, reduce


def test_part_one():
    data = [3, 4, 1, 5]
    h = Hasher(5, data)
    h.calc()
    assert reduce(mul, h.get_sparse_hash()[0:2], 1) == 12


def test_part_two():
    b_list = list("".encode("ascii"))
    assert part_two(b_list) == "a2582a3a0e66e6e86e3812dcb672a272"
    b_list = list("AoC 2017".encode("ascii"))
    assert part_two(b_list) == "33efeb34ea91902bb2f59c9920caa6cd"
    b_list = list("1,2,3".encode("ascii"))
    assert part_two(b_list) == "3efbe78a8d82f29979031a4aa0b16a9d"
    b_list = list("1,2,4".encode("ascii"))
    assert part_two(b_list) == "63960835bcdc130f0b66d7ff4f6a5a8e"
