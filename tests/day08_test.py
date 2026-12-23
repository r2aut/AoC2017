"""Unit tests for the Day 8 implementation.

The tests exercise both parts using the example input from the problem
description ("I Heard You Like Registers"):

* Part 1 - largest value held by a register after all instructions: ``1``.
* Part 2 - largest value any register ever held: ``10``.

The two answers differ on the example input precisely because ``c`` reaches
``10`` before being decremented by ``20``; :func:`test_part_two_exceeds_part_one`
isolates that behaviour with a synthetic input.

The tests use :class:`io.StringIO` so no external files are required, and they
import the public API from :mod:`aoc2017.day08`.
"""

# ruff: noqa: S101, PLR2004

from __future__ import annotations

import io

import pytest

from aoc2017.day08 import (
    Command,
    CommandParser,
    Condition,
    Processor,
    part_one,
    part_two,
)

EXAMPLE_INPUT = """\
b inc 5 if a > 1
a inc 1 if b < 5
c dec -10 if a >= 1
c inc -20 if c == 10
"""


def _commands(text: str) -> list[Command]:
    """Parse *text* into commands the same way the puzzle input is read."""
    return CommandParser.from_aoc_reader(io.StringIO(text))


def test_part_one_example() -> None:
    """The largest value held by a register after all instructions is ``1``."""
    assert part_one(_commands(EXAMPLE_INPUT)) == 1


def test_part_two_example() -> None:
    """``c`` peaks at ``10`` before being decremented to ``-10``."""
    assert part_two(_commands(EXAMPLE_INPUT)) == 10


def test_part_two_exceeds_part_one() -> None:
    """A register that dips below zero keeps its earlier high-water mark.

    ``b`` reaches 10, then ``dec``s it to 0, then ``inc``s it back to 10.
    Part 1 sees the final value ``0`` while part 2 still reports ``10``.
    """
    text = """\
b inc 10 if a == 0
b dec 10 if b > 0
"""
    assert part_one(_commands(text)) == 0
    assert part_two(_commands(text)) == 10


def test_condition_on_unknown_register_reads_zero() -> None:
    """An uninitialised register compares as ``0``."""
    text = """\
a inc 7 if zz >= 0
b dec 3 if zz > 0
c dec 1 if zz != 0
"""
    proc = Processor()
    proc.exec_all(_commands(text))
    assert proc.get_value("a") == 7
    assert proc.get_value("b") == 0
    assert proc.get_value("c") == 0


def test_disabled_instruction_leaves_register_at_zero() -> None:
    """No matching condition means the register is never created."""
    text = "a inc 5 if b > 10\n"
    proc = Processor()
    proc.exec_all(_commands(text))
    # Only ``b`` shows up in the condition, ``a`` is untouched.
    assert set(proc.registers) == {"b"}
    assert proc.get_value("a") == 0


def test_register_tracks_max_value() -> None:
    """``Register`` remembers the high-water mark, not just the current value."""
    text = """\
a inc 5 if a == 0
b dec 3 if a > 1
"""
    proc = Processor()
    proc.exec_all(_commands(text))
    assert proc.get_value("a") == 5
    assert proc.registers["a"].max_value == 5
    # ``b`` only ever holds non-positive values, so its maximum stays at 0.
    assert proc.get_value("b") == -3
    assert proc.registers["b"].max_value == 0


def test_parser_ignores_blank_and_malformed_lines() -> None:
    """Lines that do not match the instruction format are skipped."""
    text = """\

b inc 5 if a > 1
not an instruction

b inc five if a > 1
b inc 5 if a > one

"""
    assert len(_commands(text)) == 1


def test_parser_accepts_negative_and_signed_amounts() -> None:
    """``dec``/``inc`` operands may be written with an explicit sign."""
    cmds = _commands(
        """\
b inc -5 if a == 0
c dec -5 if a != 1
""",
    )
    assert [c.value for c in cmds] == [-5, -5]
    proc = Processor()
    proc.exec_all(cmds)
    # ``a`` is still 0, so ``a == 0`` holds and ``a != 1`` holds too.
    assert proc.get_value("b") == -5
    assert proc.get_value("c") == 5


@pytest.mark.parametrize(
    ("sign", "reg_value", "expected"),
    [
        ("<", 4, True),
        ("<", 5, False),
        ("<=", 5, True),
        ("<=", 6, False),
        (">", 6, True),
        (">", 5, False),
        (">=", 5, True),
        (">=", 4, False),
        ("==", 5, True),
        ("==", 4, False),
        ("!=", 4, True),
        ("!=", 5, False),
    ],
)
# The boolean parameter is positional on purpose - pytest parametrise passes it.
def test_condition_operators(sign: str, reg_value: int, expected: bool) -> None:  # noqa: FBT001
    """Every operator supported by the puzzle behaves as documented."""
    assert Condition("a", sign, 5).is_true(reg_value) is expected


def test_condition_rejects_unknown_operator() -> None:
    """An unsupported comparison raises ``ValueError`` at parse time."""
    with pytest.raises(ValueError, match="Wrong expression in input"):
        Condition("a", "=~", 5)
