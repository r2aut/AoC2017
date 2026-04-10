"""Day 21: Fractal Art."""

# ruff: noqa: S101, ANN201, PLR2004

from aoc2017.day21 import Image, prepare_data, read_data


def test_day21():
    rules = """../.# => ##./#../...
.#./..#/### => #..#/..../..../#..#
"""

    data = read_data(rules.split("\n"))
    data = prepare_data(data)
    image = Image()
    image.enhance(data, 2)
    assert image.number_on_pixels() == 12
