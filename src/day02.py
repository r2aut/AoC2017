"""Day 2: Corruption Checksum"""

from itertools import permutations


type Data = tuple[tuple[int, ...], ...]


def part_1(data: Data) -> int:
    result = 0
    for row in data:
        min_num = min(row)
        max_num = max(row)
        result += max_num - min_num
    return result


def part_2(data: Data) -> int:
    result = 0
    for row in data:
        for a, b in permutations(row, 2):
            if a % b == 0:
                result += a // b
                break
    return result


def main():
    file_name = r"puzzles/day02.txt"
    with open(file_name, encoding="utf-8") as file:
        data: Data = tuple(tuple(int(num) for num in line.split()) for line in file)
        res_1 = part_1(data)
        print(f"(Part_1) The checksum is {res_1}")
        res_2 = part_2(data)
        print(f"(Part_2) The sum of each row's result is {res_2}")


if __name__ == "__main__":
    main()
