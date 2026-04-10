"""Day 14: Disk Defragmentation."""

# ruff: noqa: S101, ANN201, PLR2004

from aoc2017.day14 import get_disk_map, part_1, part_2

TEST_KEY = "flqrgnkx"


def test_part_1():
    disk_map = get_disk_map(TEST_KEY)
    assert part_1(disk_map) == 8108
    assert part_2(disk_map) == 1242
