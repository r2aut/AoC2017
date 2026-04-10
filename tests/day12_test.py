"""Day 12: Digital Plumber."""

# ruff: noqa: S101, ANN201, PLR2004

from io import StringIO

from aoc2017.day12 import nx, read_graph

TEST_GRAPH_STR = """0 <-> 2
1 <-> 1
2 <-> 0, 3, 4
3 <-> 2, 4
4 <-> 2, 3, 6
5 <-> 6
6 <-> 4, 5
"""


def test_day12():
    with StringIO(TEST_GRAPH_STR) as file:
        g = read_graph(file)
    assert len(nx.node_connected_component(g, 0)) == 6
    assert nx.number_connected_components(g) == 2
