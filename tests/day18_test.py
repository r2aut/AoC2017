"""Day 18: Duet."""

# ruff: noqa: S101, ANN201, PLR2004

from aoc2017.day18 import part_1, part_2

TEST_PART_1 = """set a 1
add a 2
mul a a
mod a 5
snd a
set a 0
rcv a
jgz a -1
set a 1
jgz a -2
"""


def test_part_1():
    program = [line for line in TEST_PART_1.split("\n") if line]
    assert part_1(program) == 4


TEST_PART_2 = """snd 1
snd 2
snd p
rcv a
rcv b
rcv c
rcv d
"""


def test_part_2():
    program = [line for line in TEST_PART_2.split("\n") if line]
    assert part_2(program, timeout=1) == 3
