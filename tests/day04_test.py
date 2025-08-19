"""Day 4: High-Entropy Passphrases"""

from src.day04 import check_for_no_duplicates, check_for_no_anagrams


def test_part_1():
    assert check_for_no_duplicates(tuple("aa bb cc dd ee".split()))
    assert not check_for_no_duplicates(tuple("aa bb cc dd aa".split()))
    assert check_for_no_duplicates(tuple("aa bb cc dd aaa".split()))


def test_part_2():
    assert check_for_no_anagrams(tuple("abcde fghij".split()))
    assert not check_for_no_anagrams(tuple("abcde xyz ecdab".split()))
    assert check_for_no_anagrams(tuple("a ab abc abd abf abj".split()))
    assert check_for_no_anagrams(tuple("iiii oiii ooii oooi oooo".split()))
    assert not check_for_no_anagrams(tuple("oiii ioii iioi iiio".split()))
