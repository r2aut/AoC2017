"""Day 8: I Heard You Like Registers.

The puzzle simulates a tiny assembly language that operates on a set of named
registers.  Every line of the input is a single instruction::

    <reg> inc|dec <value> if <cond_reg> <sign> <cond_value>

The instruction increments (``inc``) or decrements (``dec``) the register
``<reg>`` by ``<value>`` **only** when the condition ``<cond_reg> <sign>
<cond_value>`` holds.  Registers that have not been seen yet start at ``0``,
so a condition on an unknown register is compared against zero.

Two answers are produced:

* Part 1 - the largest value held by any register after all instructions ran.
* Part 2 - the largest value ever held by any register at any moment during
  execution.  That is why :class:`Register` remembers ``max_value`` in
  addition to the current ``value``: a register can be decremented into a
  negative value and later restored, so the two maxima may differ.

The module is built from three small pieces that mirror the shape of the
instruction text: :class:`Condition` guards a single instruction, :class:`Command`
is the parsed instruction itself, and :class:`Processor` owns the registers and
applies commands.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import TYPE_CHECKING

from rich.console import Console

from aoc2017.common import P1, P2

if TYPE_CHECKING:
    from collections.abc import Callable
    from io import TextIOBase

# Comparison operators supported inside a condition, mapped to a predicate.
# A table keeps :meth:`Condition.is_true` short and makes an unsupported
# operator a single explicit check instead of a long ``match`` chain.
_COMPARATORS: dict[str, Callable[[int, int], bool]] = {
    "<": lambda a, b: a < b,
    "<=": lambda a, b: a <= b,
    ">": lambda a, b: a > b,
    ">=": lambda a, b: a >= b,
    "==": lambda a, b: a == b,
    "!=": lambda a, b: a != b,
}


class Register:
    """A named register holding an integer value.

    The register tracks two numbers: the *current* value (changed by every
    ``inc``/``dec`` that touches it) and the *maximum* value it has ever held.
    The latter is what part 2 of the puzzle asks for.
    """

    def __init__(self) -> None:
        """Create a register starting at zero."""
        self.value = 0
        self.max_value = 0

    def inc(self, value: int) -> None:
        """Increase the register by *value* and refresh ``max_value``."""
        self.value += value
        self.max_value = max(self.max_value, self.value)

    def dec(self, value: int) -> None:
        """Decrease the register by *value* and refresh ``max_value``.

        Note that a single ``dec`` can never raise the maximum above the value
        the register already had, so the update is a no-op for negative results.
        """
        self.value -= value
        self.max_value = max(self.max_value, self.value)


class Condition:
    """A guard of the form ``<reg> <sign> <value>``.

    The condition names a register by string; the actual number is supplied by
    the caller (:meth:`Condition.is_true`) because the value of a register is
    owned by :class:`Processor` and may change between instructions.
    """

    def __init__(self, reg: str, sign: str, value: int) -> None:
        """Store the register name, comparison operator and constant operand.

        Args:
            reg: Name of the register the guard reads.
            sign: One of ``<``, ``<=``, ``>``, ``>=``, ``==``, ``!=``.
            value: Constant operand the register is compared against.

        Raises:
            ValueError: If *sign* is not a supported comparison operator.

        """
        self.reg: str = reg
        self.sign: str = sign
        self.value: int = value
        if sign not in _COMPARATORS:
            mess = f"Wrong expression in input: {sign}"
            raise ValueError(mess)

    def is_true(self, reg_value: int) -> bool:
        """Apply the comparison to *reg_value*.

        Args:
            reg_value: Current value of the register named by :attr:`reg`.

        Returns:
            ``True`` when the comparison holds.

        """
        return _COMPARATORS[self.sign](reg_value, self.value)


class Command:
    """A single parsed instruction.

    The instruction is inert on its own - it only carries the data needed to
    decide whether and how a register changes.  Evaluation happens in
    :meth:`Processor.exec`.
    """

    def __init__(self, reg: str, cmd: str, value: int, cond: Condition) -> None:
        """Store the target register, operation, amount and guard.

        Args:
            reg: Name of the register that is modified.
            cmd: Either ``inc`` or ``dec``; anything else is ignored by
                :meth:`Processor.exec`.
            value: Amount to add (``inc``) or subtract (``dec``).
            cond: Guard that must hold before the operation runs.

        """
        self.reg: str = reg
        self.cmd: str = cmd
        self.value: int = value
        self.cond: Condition = cond


class CommandParser:
    """Turns puzzle input lines into :class:`Command` objects."""

    #: Matches ``reg cmd value if cond_reg cond_sign cond_value``.
    PATTERN = re.compile(r"(\w+) (inc|dec) ([+-]?\d+) if (\w+) (\S+) ([+-]?\d+)")

    @staticmethod
    def parse_line(line: str) -> Command | None:
        """Parse a single line of puzzle input.

        Args:
            line: Raw input line; surrounding whitespace is ignored.

        Returns:
            The parsed :class:`Command`, or ``None`` when the line does not
            match the expected format (blank lines, comments, …).

        """
        if m := CommandParser.PATTERN.match(line.strip()):
            return Command(m.group(1), m.group(2), int(m.group(3)), Condition(m.group(4), m.group(5), int(m.group(6))))
        return None

    @staticmethod
    def from_aoc_reader(reader: TextIOBase) -> list[Command]:
        """Read every parseable line of *reader* into a list of commands.

        Args:
            reader: Any text stream providing one instruction per line.

        Returns:
            Commands in input order; lines that do not match are skipped.

        """
        return [cmd for line in reader if (cmd := CommandParser.parse_line(line)) is not None]


class Processor:
    """Executes :class:`Command` objects against a set of registers."""

    def __init__(self) -> None:
        """Start with no registers - they are created on first use."""
        self.registers: dict[str, Register] = {}

    def get_value(self, reg: str) -> int:
        """Return the current value of *reg*, creating it at zero if needed."""
        return self.get_reg(reg).value

    def get_reg(self, reg: str) -> Register:
        """Return the :class:`Register` for *reg*, creating it at zero if needed.

        Registers therefore start implicitly at ``0``: the puzzle guarantees
        that any register used in a condition has been initialised before use.
        """
        return self.registers.setdefault(reg, Register())

    def exec(self, cmd: Command) -> None:
        """Apply *cmd* when its condition holds.

        Args:
            cmd: The instruction to evaluate.

        Notes:
            An operation name other than ``inc``/``dec`` leaves every register
            untouched instead of raising, matching the tolerant behaviour of the
            rest of the parser.

        """
        cond = cmd.cond
        if cond.is_true(self.get_value(cond.reg)):
            reg = self.get_reg(cmd.reg)
            match cmd.cmd:
                case "inc":
                    reg.inc(cmd.value)
                case "dec":
                    reg.dec(cmd.value)

    def exec_all(self, cmds: list[Command]) -> None:
        """Execute *cmds* in order.

        Args:
            cmds: Instructions exactly as they appear in the input.

        """
        for cmd in cmds:
            self.exec(cmd)

    def largest_value(self) -> int:
        """Return the largest value currently held by any register (part 1).

        Returns:
            The maximum of :attr:`Register.value`; ``0`` when no register was
            ever touched.

        """
        return max((r.value for r in self.registers.values()), default=0)

    def largest_ever_value(self) -> int:
        """Return the largest value any register has held (part 2).

        Returns:
            The maximum of :attr:`Register.max_value`; ``0`` when no register
            was ever touched.

        """
        return max((r.max_value for r in self.registers.values()), default=0)


def part_one(cmds: list[Command]) -> int:
    """Return the answer to part 1 for *cmds*.

    Args:
        cmds: Parsed instructions.

    Returns:
        The largest value held by a register after all instructions ran.

    """
    proc = Processor()
    proc.exec_all(cmds)
    return proc.largest_value()


def part_two(cmds: list[Command]) -> int:
    """Return the answer to part 2 for *cmds*.

    Args:
        cmds: Parsed instructions.

    Returns:
        The largest value any register held at any moment.

    """
    proc = Processor()
    proc.exec_all(cmds)
    return proc.largest_ever_value()


def main() -> None:
    """Read ``puzzles/day08.txt`` and print both answers with Rich."""
    file_name = r"puzzles/day08.txt"
    with Path(file_name).open(encoding="utf-8") as file:
        coms = CommandParser.from_aoc_reader(file)

    con = Console()
    con.print(f"{P1} = [green]{part_one(coms)}[/green]")
    con.print(f"{P2} = [green]{part_two(coms)}[/green]")


if __name__ == "__main__":
    main()
