"""Test module for Day 1: Inverse Captcha."""

# ruff: noqa: S101, ANN201, PLR2004

from aoc2017.day01 import part_one, part_two


def test_get_first_part_of_capture():
    assert part_one(tuple("1122")) == 3
    assert part_one(tuple("1111")) == 4
    assert part_one(tuple("1234")) == 0
    assert part_one(tuple("91212129")) == 9


def test_get_second_part_of_capture():
    assert part_two(tuple("1212")) == 6
    assert part_two(tuple("1221")) == 0
    assert part_two(tuple("123425")) == 4
    assert part_two(tuple("123123")) == 12
    assert part_two(tuple("12131415")) == 4
