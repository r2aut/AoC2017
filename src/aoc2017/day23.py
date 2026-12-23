"""Day 23: Coprocessor Conflagration."""

from pathlib import Path
from string import ascii_lowercase
from typing import TYPE_CHECKING

from rich.console import Console

from aoc2017.common import P1, P2, stopwatch

if TYPE_CHECKING:
    from collections.abc import Iterable


class Coprocessor:
    """Coprocessor with eight registers (a-h) and a small instruction set."""

    def __init__(self) -> None:
        self.registers: dict[str, int] = {}
        self.programm: list[str] = []
        self.position: int = 0
        self.terminated: bool = True
        self.mul_counter: int = 0

    def __repr__(self) -> str:
        return f"{{regs={self.registers} pos={self.position} mul={self.mul_counter}}}"

    def __getitem__(self, reg: str) -> int:
        """Get value of the register."""
        if reg not in ascii_lowercase:
            mess = f"Wrong name for register {reg}"
            raise ValueError(mess)
        return self.registers.get(reg, 0)

    def __setitem__(self, reg: str, value: int) -> None:
        """Set value of the register."""
        if reg not in ascii_lowercase:
            mess = f"Wrong name for register {reg}"
            raise ValueError(mess)
        self.registers[reg] = value

    def load(self, programm: list[str]) -> None:
        """Load program to the coprocessor."""
        self.programm = programm.copy()

    def get_value(self, arg: str) -> int:
        """Get value of argument (from register or literal)."""
        if arg in ascii_lowercase:
            return self[arg]  # value from register
        else:  # noqa: RET505
            return int(arg)  # value from argument

    def cmd_set(self, reg: str, value: int) -> None:
        self[reg] = value
        self.position += 1

    def cmd_sub(self, reg: str, value: int) -> None:
        self[reg] -= value
        self.position += 1

    def cmd_mul(self, reg: str, value: int) -> None:
        self[reg] *= value
        self.mul_counter += 1
        self.position += 1

    def cmd_jnz(self, reg: str, value: int) -> None:
        if self.get_value(reg) != 0:
            self.position += value
        else:
            self.position += 1

    def exec_cmd(self) -> None:
        """Execute one command pointed by self.position."""
        if 0 <= self.position < len(self.programm):
            instruction = self.programm[self.position]
            cmd, *arg = instruction.split(" ")
            match cmd:
                case "set":
                    self.cmd_set(arg[0], self.get_value(arg[1]))
                case "sub":
                    self.cmd_sub(arg[0], self.get_value(arg[1]))
                case "mul":
                    self.cmd_mul(arg[0], self.get_value(arg[1]))
                case "jnz":
                    self.cmd_jnz(arg[0], self.get_value(arg[1]))

        else:  # terminate if out of programm
            self.terminated = True

    def run(self) -> int:
        """Run program until terminated and return the number of mul invocations."""
        self.terminated = False
        while not self.terminated:
            self.exec_cmd()
        return self.mul_counter


def read_programm(file: Iterable) -> list[str]:
    """Read program from file."""
    return [line.strip() for line in file if line.strip()]


def simplify_programm(programm: list[str]) -> list[str]:
    """Simplify the program: replace the nested loops with a direct computation.

    The program counts composite numbers in [b, c] with step 17
    where b = initial_b * 100 + 100000 and c = b + 17000.
    We replace the slow nested loops with an efficient sieve.
    """
    # Extract initial b value from the first line
    first_line = programm[0]  # "set b 79"
    initial_b = int(first_line.split()[2])

    # Compute the range
    b = initial_b * 100 + 100000
    c = b + 17000

    # Count composite numbers in [b, c] with step 17 using a sieve
    sieve_size = c + 1
    is_prime = [True] * sieve_size
    is_prime[0] = is_prime[1] = False

    for i in range(2, int(sieve_size**0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, sieve_size, i):
                is_prime[j] = False

    # Count composite numbers with step 17
    composite_count = 0
    for n in range(b, c + 1, 17):
        if not is_prime[n]:
            composite_count += 1

    # Return a simple program that just outputs the result
    return [f"set h {composite_count}", "jnz 0 0"]


@stopwatch
def part_1(programm: list[str]) -> int:
    """Part 1 solution: run the program in debug mode and count mul invocations."""
    coprocessor = Coprocessor()
    coprocessor.load(programm)
    return coprocessor.run()


@stopwatch
def part_2(programm: list[str]) -> int:
    """Part 2 solution: run the simplified program (without the debug mode guard)."""
    coprocessor = Coprocessor()
    coprocessor.load(simplify_programm(programm))
    coprocessor.run()
    return coprocessor.registers.get("h", 0)


@stopwatch
def main() -> None:

    file_name = r"puzzles/day23.txt"
    with Path(file_name).open(encoding="utf-8") as file:
        programm = read_programm(file)

    res_1 = part_1(programm)
    res_2 = part_2(programm)

    con = Console()
    con.print(f"{P1} = [green]{res_1}[/green]")
    con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
