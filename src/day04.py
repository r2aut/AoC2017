"""Day 4: High-Entropy Passphrases"""

from itertools import combinations
from collections import Counter

type Row = tuple[str, ...]
type Data = tuple[Row, ...]


def check_for_no_duplicates(row: Row) -> bool:
    result = True
    for a, b in combinations(row, 2):
        if a == b:
            result = False
            break
    return result


def check_for_no_anagrams(row: Row) -> bool:
    result = True
    for a, b in combinations(row, 2):
        cnt_a = Counter(a)
        cnt_b = Counter(b)
        if cnt_a == cnt_b:
            result = False
            break
    return result


def calc_valid_rows(data: Data, validation_rule) -> int:
    cnt = 0
    for row in data:
        if validation_rule(row):
            cnt += 1
    return cnt


def main():
    file_name = r"puzzles/day04.txt"
    with open(file_name, encoding="utf-8") as file:
        data: Data = tuple(tuple(word for word in line.split()) for line in file)

        res_1 = calc_valid_rows(data, check_for_no_duplicates)
        print(f"(Part_1) {res_1} passphrases are valid")
        res_2 = calc_valid_rows(data, check_for_no_anagrams)
        print(f"(Part_2) {res_2} passphrases are valid")


if __name__ == "__main__":
    main()
