"""Day 23: Coprocessor Conflagration."""

# ruff: noqa: S101, ANN201, PLR2004

from io import StringIO

from aoc2017.day23 import part_1, part_2, read_programm, simplify_programm

TEST_DATA = """set b 10
set c b
jnz a 2
jnz 1 5
mul b 100
sub b -100000
set c b
sub c -17000
set f 1
set d 2
set e 2
set g d
mul g e
sub g b
jnz g 2
set f 0
sub e -1
set g e
sub g b
jnz g -8
sub d -1
set g d
sub g b
jnz g -13
jnz f 2
sub h -1
set g b
sub g c
jnz g 2
jnz 1 3
sub b -17
jnz 1 -23
"""


def test_day23():
    with StringIO(TEST_DATA) as file:
        programm = read_programm(file)

    assert part_1(programm) == 64  # the debug mode guard stops the program early
    assert part_2(programm) == 910  # the simplified program counts non-primes in [101000, 118000) with step 17
    assert len(simplify_programm(programm)) == 2
