"""Test module for Day 1: Inverse Captcha"""

from src.day01 import calc_part_1, calc_part_2


def test_get_first_part_of_capture():
    """Test for function get_first_part_of_capture"""
    assert calc_part_1(tuple("1122")) == 3
    assert calc_part_1(tuple("1111")) == 4
    assert calc_part_1(tuple("1234")) == 0
    assert calc_part_1(tuple("91212129")) == 9


def test_get_second_part_of_capture():
    """Test for function get_second_part_of_capture"""
    assert calc_part_2(tuple("1212")) == 6
    assert calc_part_2(tuple("1221")) == 0
    assert calc_part_2(tuple("123425")) == 4
    assert calc_part_2(tuple("123123")) == 12
    assert calc_part_2(tuple("12131415")) == 4
