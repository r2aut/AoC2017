"""Day 2: Corruption Checksum"""

from itertools import permutations
from typing import Optional, Sequence


type Data = tuple[tuple[int, ...], ...]


def get_data(file) -> Data:
    return tuple(tuple(int(num) for num in line.split()) for line in file)


def calc_part_1(data: Data) -> int:

    return sum(max(row) - min(row) for row in data)


def get_evenly_divisible_pair(seq: Sequence) -> Optional[tuple[int, int]]:
    """Get pair of items where a divides b without rest"""

    for a, b in permutations(seq, 2):
        if a % b == 0:
            return (a, b)
    return None  # no such pair


def calc_part_2(data: Data) -> int:

    pairs = [get_evenly_divisible_pair(row) for row in data]
    return sum(pair[0] // pair[1] for pair in pairs if pair is not None)


def main():
    file_name = r"puzzles/day02.txt"
    with open(file_name, encoding="utf-8") as file:
        data: Data = get_data(file)

        res_1 = calc_part_1(data)
        print(f"(Part_1) The checksum is {res_1}")

        res_2 = calc_part_2(data)
        print(f"(Part_2) The sum of each row's result is {res_2}")


if __name__ == "__main__":
    main()
