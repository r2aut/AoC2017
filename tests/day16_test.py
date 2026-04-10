"""Test module for Day 16: Permutation Promenade."""

# ruff: noqa: S101, ANN201

from io import StringIO

import aoc2017.day16 as src


def test_read_dance_program():
    """Test for reading dance program."""
    with StringIO("s1,x3/4,pe/b") as file:
        assert src.read_dance_program(file) == ["s1", "x3/4", "pe/b"]


def test_process_dance_program():
    """Test for processing dance programm ones."""
    with StringIO("s1,x3/4,pe/b") as file:
        prog = src.read_dance_program(file)
        dc = src.DanceClub(5)
        src.process_dance_program(dc, prog)
        assert str(dc) == "baedc"


def test_process_dance_program_until_repetition():
    """Test for processing dance programm untill state repeats."""
    with StringIO("s1,x3/4,pe/b") as file:
        prog = src.read_dance_program(file)
        dc = src.DanceClub(5)
        src.process_dance_program_until_repetition(dc, prog)
        assert str(dc) == "abcde"


def test_dance_club_class_creation():
    """Test for dance club creation."""
    assert str(src.DanceClub(5)) == "abcde"
    assert str(src.DanceClub()) == "abcdefghijklmnop"


def test_dance_clab_class_spin():
    """Test for spin dance move."""
    dc = src.DanceClub(5)
    dc.spin(3)
    assert str(dc) == "cdeab"


def test_dance_clab_class_exchange():
    """Test for exchange dance move."""
    dc = src.DanceClub(5)
    dc.exchange(2, 4)
    assert str(dc) == "abedc"


def test_dance_clab_class_partner():
    """Test for partner dance move."""
    dc = src.DanceClub(5)
    dc.partner("a", "d")
    assert str(dc) == "dbcae"


def test_dance_clab_class_general():
    """Test for general dance move."""
    dc = src.DanceClub(5)
    dc.dance_move("s1")
    assert str(dc) == "eabcd"
    dc.dance_move("x3/4")
    assert str(dc) == "eabdc"
    dc.dance_move("pe/b")
    assert str(dc) == "baedc"
