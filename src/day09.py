"""Day 9: Stream Processing"""


def filtered_stream(str_stream: str, filter_garbage=True) -> str:
    """Filter stream from canceled characters and from garbage if needed"""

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
    """Calculate the total score of the stream"""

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
    """Calculate the number of garbage characters, canceled characters excluded"""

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


def main() -> None:
    file_name = r"puzzles/day09.txt"
    with open(file_name, encoding="utf-8") as file:
        str_stream = file.readline().strip()

    res1 = calc_score(filtered_stream(str_stream))
    print(f"The total score is {res1}.")
    res2 = calc_garbage(filtered_stream(str_stream, filter_garbage=False))
    print(f"{res2} non-canceled characters are within the garbage.")


if __name__ == "__main__":
    main()
