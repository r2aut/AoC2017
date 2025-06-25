"""Day 13: Packet Scanners"""

from io import StringIO
from src.day13 import read_data, check_fine, get_safe_delay, Firewall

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
