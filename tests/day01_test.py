"""Test module for Day 1: Inverse Captcha"""

from io import StringIO
import src.day01 as src


def test_get_sequence():
    """Test for function get_sequence"""
    with StringIO("1234567890\n") as file:
        assert src.get_sequence(file) == "1234567890"
    with StringIO("\n") as file:
        assert src.get_sequence(file) == ""
    with StringIO("") as file:
        assert src.get_sequence(file) == ""


def test_get_first_part_of_capture():
    """Test for function get_first_part_of_capture"""
    assert src.get_first_part_of_capture(tuple("1122")) == 3
    assert src.get_first_part_of_capture(tuple("1111")) == 4
    assert src.get_first_part_of_capture(tuple("1234")) == 0
    assert src.get_first_part_of_capture(tuple("91212129")) == 9


def test_get_second_part_of_capture():
    """Test for function get_second_part_of_capture"""
    assert src.get_second_part_of_capture(tuple("1212")) == 6
    assert src.get_second_part_of_capture(tuple("1221")) == 0
    assert src.get_second_part_of_capture(tuple("123425")) == 4
    assert src.get_second_part_of_capture(tuple("123123")) == 12
    assert src.get_second_part_of_capture(tuple("12131415")) == 4
