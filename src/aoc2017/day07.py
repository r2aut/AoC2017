"""Advent of Code 2017 - Day 7: Recursive Circus.

The module contains two public functions used by the tests:

``part_one(file)``
    Return the name of the bottom program.

``part_two(file)``
    Return the corrected weight for the single unbalanced program.

Both accept a ``TextIOBase`` stream -  this mirrors how other days in the
project are exercised.  The implementation follows the style of the rest of
the repository: type hints use built-in containers, docstrings describe each
function and the code is fully typed.

The logic is straightforward:

* Parse every line into a ``Node`` that stores its weight and a list of child
  names.
* The root node is the only one never referenced as a child.
* For part 2 compute the total weight of each subtree.  When a node has
  children with differing totals we identify the outlier and adjust its own
  weight so that its total matches the majority value.

The module also provides ``main`` for manual execution - it prints the two
answers using Rich, mirroring :func:`src.aoc2017.day06.main`.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

from rich.console import Console

if TYPE_CHECKING:
    from io import TextIOBase

# Public API - kept for consistency with the rest of the package.
P1 = "Part 1"
P2 = "Part 2"


@dataclass
class Node:
    weight: int
    children: list[str]


def _parse_input(file: TextIOBase) -> dict[str, Node]:
    """Parse the puzzle input into a mapping of program names.

    Each line has the form ``name (weight)`` or
    ``name (weight) -> child1, child2, …``.
    """
    nodes: dict[str, Node] = {}
    for raw in file:
        line = raw.strip()
        if not line:
            continue
        parts = line.split("->")
        left = parts[0].strip()
        name_part, weight_part = left.split("(")
        name = name_part.strip()
        weight = int(weight_part.rstrip(")"))
        children: list[str] = []
        if len(parts) == 2:  # noqa: PLR2004
            children = [c.strip() for c in parts[1].split(",")]
        nodes[name] = Node(weight, children)
    return nodes


def part_one(file: TextIOBase) -> str:
    """Return the name of the bottom program."""
    nodes = _parse_input(file)
    all_children = {c for n in nodes.values() for c in n.children}
    roots = [name for name in nodes if name not in all_children]
    # The puzzle guarantees a single root.
    return roots[0]


def _total_weight(node: str, nodes: dict[str, Node], memo: dict[str, int]) -> int:
    """Recursively compute the total weight of *node* including its subtree."""
    if node in memo:
        return memo[node]
    total = nodes[node].weight
    for child in nodes[node].children:
        total += _total_weight(child, nodes, memo)
    memo[node] = total
    return total


def part_two(file: TextIOBase) -> int:
    """Return the corrected weight for the single unbalanced program.

    The function walks the tree post-order.  For each node it calculates the
    total weight of its children and checks whether they are all equal.  If a
    mismatch is found, the child whose total differs from the others is the
    culprit - we compute the difference between the majority total and that
    child's total and adjust the child's own weight accordingly.
    The function returns the corrected weight as soon as it is discovered; any
    deeper imbalance will never be reached because the puzzle guarantees a
    single offending node.
    """
    nodes = _parse_input(file)
    all_children = {c for n in nodes.values() for c in n.children}
    root = next(name for name in nodes if name not in all_children)

    def dfs(node: str) -> tuple[int, int | None]:
        """Return ``(total_weight, corrected_weight_or_None)``.

        *total_weight* is the sum of this node's weight and its children's
        totals.  *corrected_weight_or_None* propagates the answer up once it
        has been found.
        """
        child_totals: list[int] = []
        for c in nodes[node].children:
            sub_total, corr = dfs(c)
            if corr is not None:
                return 0, corr  # propagate upward without caring about total
            child_totals.append(sub_total)

        if len(child_totals) > 1 and len(set(child_totals)) > 1:
            counts = Counter(child_totals)
            outlier_weight = min(counts.items(), key=lambda kv: kv[1])[0]
            correct_weight = max(counts.items(), key=lambda kv: kv[1])[0]
            diff = correct_weight - outlier_weight
            # Find the child with the outlier total.
            for c, tot in zip(nodes[node].children, child_totals, strict=False):
                if tot == outlier_weight:
                    return 0, nodes[c].weight + diff
        total = nodes[node].weight + sum(child_totals)
        return total, None

    _, result = dfs(root)
    if result is None:
        mess = "No unbalanced node found - input may be incorrect"
        raise ValueError(mess)
    return result


def main() -> None:
    """Entry point used by ``python -m aoc2017.day07``.

    Reads the puzzle input from ``puzzles/day07.txt`` and prints the answers to
    the console using Rich for colourised output.  The unit tests import
    :func:`part_one` and :func:`part_two` directly, so this function is only
    used when running the module manually.
    """
    file_name = r"puzzles/day07.txt"
    with Path(file_name).open(encoding="utf-8") as file:
        res_1 = part_one(file)
    # ``file`` is exhausted after the first call; reopen it for part two.
    with Path(file_name).open(encoding="utf-8") as file:
        res_2 = part_two(file)

    con = Console()
    con.print(f"{P1} = [green]{res_1}[/green]")
    con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
