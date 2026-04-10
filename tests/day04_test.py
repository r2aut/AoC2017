"""Day 4: High-Entropy Passphrases."""

# ruff: noqa: S101, ANN201, SIM905

from aoc2017.day04 import check_for_no_anagrams, check_for_no_duplicates


def test_part_one():
    assert check_for_no_duplicates(tuple("aa bb cc dd ee".split()))
    assert not check_for_no_duplicates(tuple("aa bb cc dd aa".split()))
    assert check_for_no_duplicates(tuple("aa bb cc dd aaa".split()))


def test_part_two():
    assert check_for_no_anagrams(tuple("abcde fghij".split()))
    assert not check_for_no_anagrams(tuple("abcde xyz ecdab".split()))
    assert check_for_no_anagrams(tuple("a ab abc abd abf abj".split()))
    assert check_for_no_anagrams(tuple("iiii oiii ooii oooi oooo".split()))
    assert not check_for_no_anagrams(tuple("oiii ioii iioi iiio".split()))
