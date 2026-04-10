"""Day 12: Digital Plumber."""

from pathlib import Path
from typing import TYPE_CHECKING

import networkx as nx
from rich.console import Console

from aoc2017.common import P1, P2, stopwatch

if TYPE_CHECKING:
    from io import TextIOBase


def read_graph(file: TextIOBase) -> nx.Graph:
    """Read the graph from string representation."""
    g = nx.Graph()
    lines = []
    lines = file.read().splitlines()
    for line in lines:
        node_strs = line.split("<->")
        node1 = int(node_strs[0].strip())  # the node before <->
        nodes2 = [int(node.strip()) for node in node_strs[1].split(",")]  # nodes after <->
        for node2 in nodes2:
            if node1 != node2:
                g.add_edge(node1, node2)
            else:  # exclude self loops
                g.add_node(node1)
    return g


@stopwatch
def part_one(g: nx.Graph) -> int:
    return len(nx.node_connected_component(g, 0))  # gets number of nodes connected to the node 0


@stopwatch
def part_two(g: nx.Graph) -> int:
    return nx.number_connected_components(g)  # get number of graph parts, that not connected to each other


@stopwatch
def main() -> None:

    with Path("puzzles/day12.txt").open(encoding="utf-8") as file:
        g = read_graph(file)
    res_1 = part_one(g)
    res_2 = part_two(g)
    con = Console()
    con.print(f"{P1} = [green]{res_1}[/green]")
    con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
