"""Day 9: Stream Processing."""

from pathlib import Path

from rich.console import Console

from aoc2017.common import P1, P2, stopwatch


def filtered_stream(str_stream: str, filter_garbage: bool = True) -> str:  # noqa: FBT001, FBT002
    """Filter stream from canceled characters and from garbage if needed."""
    garbage = False
    canceled = False
    flt_stream: list[str] = []
    for ch in str_stream:
        if canceled:
            canceled = False
        elif ch == "!":
            canceled = True
        elif filter_garbage and garbage:
            if ch == ">":
                garbage = False
        elif filter_garbage and ch == "<":
            garbage = True
        else:
            flt_stream.append(ch)

    return "".join(flt_stream)


def calc_score(str_stream: str) -> int:
    """Calculate the total score of the stream."""
    level = 0
    score = 0

    for ch in str_stream:
        if ch == "{":
            level += 1
            score += level
        elif ch == "}":
            level -= 1

    return score


def calc_garbage(srt_stream: str) -> int:
    """Calculate the number of garbage characters, canceled characters excluded."""
    garbage = False
    garbage_count = 0
    for ch in srt_stream:
        if not garbage and ch == "<":
            garbage = True
        elif garbage and ch == ">":
            garbage = False
        elif garbage:
            garbage_count += 1
        else:  # nothing to do
            pass
    return garbage_count


@stopwatch
def part_one(str_stream: str) -> int:
    return calc_score(filtered_stream(str_stream))


@stopwatch
def part_two(str_stream: str) -> int:
    return calc_garbage(filtered_stream(str_stream, filter_garbage=False))


@stopwatch
def main() -> None:
    file_name = r"puzzles/day09.txt"
    with Path(file_name).open(encoding="utf-8") as file:
        str_stream = file.readline().strip()

    res_1: int = part_one(str_stream)
    res_2: int = part_two(str_stream)

    con = Console()
    con.print(f"{P1} = [green]{res_1}[/green]")
    con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
