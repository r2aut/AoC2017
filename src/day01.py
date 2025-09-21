"""Day 1: Inverse Captcha"""

from collections.abc import Sequence


def get_pairs_gen(seq: Sequence, dist=1):
    """Get generator of pairs of digits for capture calculation"""
    for num, item in enumerate(seq):
        yield (int(item), int(seq[(num + dist) % len(seq)]))


def calc_part_1(seq: Sequence) -> int:
    """Calculates the first part of the capture"""

    return sum(a for a, b in get_pairs_gen(seq) if a == b)


def calc_part_2(seq: Sequence) -> int:
    """Calculates the second part of the capture"""

    return sum(a for a, b in get_pairs_gen(seq, len(seq) // 2) if a == b)


def main():
    file_name = r"puzzles/day01.txt"
    with open(file_name, encoding="utf-8") as file:
        seq = file.readline().rstrip()

    res1 = calc_part_1(seq)
    res2 = calc_part_2(seq)

    print(f"(Part 1) The capture is {res1}")
    print(f"(Part 2) The capture is {res2}")


if __name__ == "__main__":
    main()
