"""Day 15: Dueling Generators."""

# ruff: noqa: S101, ANN201, PLR2004

from io import StringIO

from aoc2017.day15 import Generator, count_matching, read_data

TEST_DATA = """Generator A starts with 65
Generator B starts with 8921
"""


def test_read_data():
    with StringIO(TEST_DATA) as file:
        assert read_data(file) == (65, 8921)


def test_generator_next():
    gen = Generator(65, 16807)
    assert gen.next() == 1092455
    assert gen.next() == 1181022009


def test_generator_divisor():
    gen = Generator(65, 16807, divisor=4)
    assert gen.next() == 1352636452


def test_count_matching():
    gen_a = Generator(65, 16807)
    gen_b = Generator(8921, 48271)
    assert count_matching(gen_a, gen_b, 5) == 1


def test_part_one():
    gen_a = Generator(65, 16807)
    gen_b = Generator(8921, 48271)
    assert count_matching(gen_a, gen_b, 40_000_000) == 588


def test_part_two():
    gen_a = Generator(65, 16807, divisor=4)
    gen_b = Generator(8921, 48271, divisor=8)
    assert count_matching(gen_a, gen_b, 5_000_000) == 309
