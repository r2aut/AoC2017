"""Day 25: The Halting Problem."""

import re
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

from rich.console import Console

from aoc2017.common import P1, stopwatch

if TYPE_CHECKING:
    from io import TextIOBase

type Address = int
type Value = int
DEFAULT_VALUE = 0


@dataclass
class State:
    """State of Turing machine."""

    name: str
    value_for_0: Value
    move_distance_for_0: Address
    next_state_name_for_0: str
    value_for_1: Value
    move_distance_for_1: Address
    next_state_name_for_1: str

    def get_next_value(self, value: Value) -> Value:
        if value:
            return self.value_for_1
        return self.value_for_0

    def get_next_state_name(self, value: Value) -> str:
        if value:
            return self.next_state_name_for_1
        return self.next_state_name_for_0

    def get_next_cursor(self, cursor: Address, value: Value) -> Address:
        if value:
            return cursor + self.move_distance_for_1
        return cursor + self.move_distance_for_0


class TuringMachine:
    """Turing machine."""

    def __init__(self, tape: dict[Address, Value], states: dict[str, State], cursor: Address, init_state: State, steps_for_check: int) -> None:
        self.tape: dict[Address, Value] = tape
        self.states: dict[str, State] = states
        self.cursor: Address = cursor
        self.state: State = init_state
        self.steps_for_check: int = steps_for_check

    def __repr__(self) -> str:
        result: str = ""
        min_adr = min(self.tape.keys()) if len(self.tape) else 0
        max_adr = max(self.tape.keys()) if len(self.tape) else 0
        for i in range(min_adr, max_adr + 1):
            result += str(self.tape.get(i, 0))
        return result

    def exec(self) -> None:
        cur_value = self.tape.get(self.cursor, DEFAULT_VALUE)
        next_value = self.state.get_next_value(cur_value)
        next_cursor = self.state.get_next_cursor(self.cursor, cur_value)
        next_state_name = self.state.get_next_state_name(cur_value)
        self.tape[self.cursor] = next_value
        self.cursor = next_cursor
        self.state = self.states[next_state_name]

    @stopwatch
    def run_for_check(self) -> None:
        """Execute steps to get checksum."""
        for _ in range(self.steps_for_check):
            self.exec()

    @property
    def checksum(self) -> int:
        return len([v for v in self.tape.values() if v == 1])


def search_value(pattern: str, line: str, default: Value) -> Value:
    """Search value in string."""
    m = re.search(pattern, line)
    return int(m.group(1)) if m else default


def search_move_distance(pattern: str, line: str) -> Address:
    """Search move distance from string."""
    m = re.search(pattern, line)
    if m and m.group(1) == "one":
        if m.group(2) == "left":
            return -1
        if m.group(2) == "right":
            return 1
        raise ValueError
    raise ValueError


def search_name(pattern: str, line: str, default: str) -> str:
    m = re.search(pattern, line)
    return m.group(1) if m else default


def read_state(line_block: list[str]) -> State:
    """Read state from line block."""
    name: str = search_name(r"In state (\w):", line_block[0], "A")

    value_for_0: int = search_value(r"Write the value (\d)", line_block[2], 0)
    distance_for_0: int = search_move_distance(r"Move (\w*) slot to the (\w*).", line_block[3])
    next_state_name_for_0: str = search_name(r"Continue with state (\w).", line_block[4], "A")

    value_for_1: int = search_value(r"Write the value (\d)", line_block[6], 0)
    distance_for_1: int = search_move_distance(r"Move (\w*) slot to the (\w*).", line_block[7])
    next_state_name_for_1: str = search_name(r"Continue with state (\w).", line_block[8], "A")

    return State(name, value_for_0, distance_for_0, next_state_name_for_0, value_for_1, distance_for_1, next_state_name_for_1)


def read_machine(file: TextIOBase) -> TuringMachine:
    """Read Turing machine from file."""
    line = file.readline()
    begin_state = search_name(r"Begin in state (\w).", line, "A")

    line = file.readline()
    step_number = search_value(r"Perform a diagnostic checksum after (\d*) steps.", line, 0)

    line = file.readline()  # skip empty line

    states: dict[str, State] = {}
    line: str = file.readline()
    while len(line) != 0:
        line_block: list[str] = []
        while not (line == "\n" or len(line) == 0):
            line_block.append(line)
            line = file.readline()
        state: State = read_state(line_block)
        states[state.name] = state
        line = file.readline()

    tape: dict[Address, Value] = {}
    return TuringMachine(tape, states, 0, states[begin_state], step_number)


def main() -> None:
    path = "puzzles/day25.txt"
    with Path(path).open(encoding="utf-8") as file:
        machine = read_machine(file)
        machine.run_for_check()
        res_1 = machine.checksum
        con = Console()
        con.print(f"{P1} = [green]{res_1}[/green]")


if __name__ == "__main__":
    main()
