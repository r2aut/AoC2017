"""Day 13: Packet Scanners."""

# ruff: noqa: S101, ANN201, PLR2004

from io import StringIO

from aoc2017.day13 import Firewall, check_fine, get_safe_delay, read_data

TEST_DATA = """0: 3
1: 2
4: 4
6: 4
"""


def test_part_one():
    with StringIO(TEST_DATA) as file:
        data = read_data(file)
        firewall = Firewall(data)
        assert check_fine(firewall) == 24


def test_part_two():
    with StringIO(TEST_DATA) as file:
        data = read_data(file)
        firewall = Firewall(data)
        assert get_safe_delay(firewall) == 10
