"""Day 20: Particle Swarm."""

# ruff: noqa: S101, ANN201

from io import StringIO

from aoc2017.day20 import read_swarm

TEST_DATA_1 = """p=< 3,0,0>, v=< 2,0,0>, a=<-1,0,0>
p=< 4,0,0>, v=< 0,0,0>, a=<-2,0,0>
"""


def test_part_1():
    with StringIO(TEST_DATA_1) as file:
        swarm = read_swarm(file)
        swarm.move(10)
        assert swarm.nearest_particle().number == 0


TEST_DATA_2 = """p=<-6,0,0>, v=< 3,0,0>, a=< 0,0,0>
p=<-4,0,0>, v=< 2,0,0>, a=< 0,0,0>
p=<-2,0,0>, v=< 1,0,0>, a=< 0,0,0>
p=< 3,0,0>, v=<-1,0,0>, a=< 0,0,0>
"""


def test_part_2():
    with StringIO(TEST_DATA_2) as file:
        swarm = read_swarm(file)
        swarm.move(10, allow_collisions=False)
        assert len(swarm) == 1
