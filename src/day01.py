"""Day 1: Inverse Captcha"""


class CirularArray:
    """Circular array for calculating capture"""

    def __init__(self, array, shift=1) -> None:
        self.current_pos = 0
        self.array = array
        self.shift = shift

    def __repr__(self) -> str:
        return self.array

    def __iter__(self):
        return self

    def __next__(self) -> int:
        result = 0
        # print(self.array)
        next_pos = (self.current_pos + self.shift) % len(self.array)
        if self.current_pos >= len(self.array):
            raise StopIteration
        if self.array[self.current_pos] == self.array[next_pos]:
            result = int(self.array[self.current_pos])
        self.current_pos += 1
        return result


def get_sequence(file) -> tuple:
    """Reads data from file and returns str"""
    return file.readline().rstrip()


def get_first_part_of_capture(array: tuple) -> int:
    """Calculates the first part of capture"""
    cir_arr = CirularArray(array)
    return sum(cir_arr)


def get_second_part_of_capture(array: tuple) -> int:
    """Calculates the second part of the capture"""
    cir_arr = CirularArray(array, len(array) // 2)
    return sum(cir_arr)


def main():
    """main entry point"""

    file_name = r"puzzles/day01.txt"
    with open(file_name, encoding="utf-8") as file:
        seq = get_sequence(file)

    print(f"The first part of the capture is {get_first_part_of_capture(seq)}")
    print(f"The second part of the capture is {get_second_part_of_capture(seq)}")


if __name__ == "__main__":
    main()
