"""Day 21: Fractal Art"""

from src.day21 import read_data, prepare_data, Image


def test_day21():
    rules = """../.# => ##./#../...
.#./..#/### => #..#/..../..../#..#
"""

    data = read_data(rules.split("\n"))
    data = prepare_data(data)
    image = Image()
    image.enhance(data, 2)
    assert image.number_on_pixels() == 12
