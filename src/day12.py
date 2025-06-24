"""Day 12: Digital Plumber"""

import networkx as nx


def read_graph(file) -> nx.Graph:
    """Read the graph from string representation"""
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


def main():

    with open("puzzles/day12.txt", encoding="utf-8") as file:
        g = read_graph(file)
    res1 = len(nx.node_connected_component(g, 0))  # gets number of nodes connected to the node 0
    print(f"(Part One) {res1} programs are in the group that contains program ID 0")
    res2 = nx.number_connected_components(g)  # get number of graph parts, that not connected to each other
    print(f"(Part Two) {res2} groups are there in total")


if __name__ == "__main__":
    main()
