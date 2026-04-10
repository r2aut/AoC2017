"""Day 9: Stream Processing unit tests."""

# ruff: noqa: S101, ANN201

from aoc2017.day09 import calc_garbage, calc_score, filtered_stream


def test_part_one():

    test_str_stream = (
        (r"{}", 1),
        (r"{{{}}}", 6),
        (r"{{},{}}", 5),
        (r"{{{},{},{{}}}}", 16),
        (r"{<a>,<a>,<a>,<a>}", 1),
        (r"{{<ab>},{<ab>},{<ab>},{<ab>}}", 9),
        (r"{{<!!>},{<!!>},{<!!>},{<!!>}}", 9),
        (r"{{<a!>},{<a!>},{<a!>},{<ab>}}", 3),
    )

    for test_pair in test_str_stream:
        str_stream, result = test_pair
        str_stream = filtered_stream(str_stream)
        assert calc_score(str_stream) == result


def test_part_two():

    test_str_stream = (
        (r"<>", 0),
        (r"<random characters>", 17),
        (r"<<<<>", 3),
        (r"<{!>}>", 2),
        (r"<!!>", 0),
        (r"<!!!>>", 0),
        ("""<{o"i!a,<{i<a>""", 10),
    )

    for test_pair in test_str_stream:
        str_stream, result = test_pair
        str_stream = filtered_stream(str_stream, filter_garbage=False)
        assert calc_garbage(str_stream) == result
