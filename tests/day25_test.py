"""Day 25: The Halting Problem."""

# ruff: noqa: S101, ANN201, PLR2004

from io import StringIO

from aoc2017.day25 import read_machine

TEST_DATA = """Begin in state A.
Perform a diagnostic checksum after 6 steps.

In state A:
  If the current value is 0:
    - Write the value 1.
    - Move one slot to the right.
    - Continue with state B.
  If the current value is 1:
    - Write the value 0.
    - Move one slot to the left.
    - Continue with state B.

In state B:
  If the current value is 0:
    - Write the value 1.
    - Move one slot to the left.
    - Continue with state A.
  If the current value is 1:
    - Write the value 1.
    - Move one slot to the right.
    - Continue with state A.
"""


def test_day24():
    machine = read_machine(StringIO(TEST_DATA))
    machine.run_for_check()
    assert machine.checksum == 3
