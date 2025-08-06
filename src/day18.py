"""Day 18: Duet"""

from string import ascii_lowercase
from typing import override

from multiprocessing import Queue
from multiprocessing import queues
from queue import Empty
from concurrent import futures


class SoundCard:
    """Soundcard from the first part"""

    def __init__(self):
        self.registers: dict[str, int] = {}
        self.sound_freq: int = 0
        self.position: int = 0
        self.programm: list = []
        self.terminated: bool = True
        self.counter = 0

    def __repr__(self):
        return f"{{regs={repr(self.registers)} pos={self.position}}}"

    def __getitem__(self, reg: str) -> int:
        """Get value of the register"""
        assert reg in ascii_lowercase
        return self.registers.get(reg, 0)

    def __setitem__(self, reg: str, value: int):
        """Set value of the register"""
        assert reg in ascii_lowercase
        self.registers[reg] = value

    def load(self, programm: list):
        self.programm = programm.copy()

    def get_value(self, arg: str) -> int:
        """Get value of argument (from register or program)"""
        if arg in ascii_lowercase:
            return self[arg]  # value from register
        else:
            return int(arg)  # value from argument

    def cmd_snd(self, value):
        self.sound_freq = value
        self.position += 1

    def cmd_set(self, reg, value):
        self[reg] = value
        self.position += 1

    def cmd_add(self, reg, value):
        self[reg] += value
        self.position += 1

    def cmd_mul(self, reg, value):
        self[reg] *= value
        self.position += 1

    def cmd_mod(self, reg, value):
        self[reg] %= value
        self.position += 1

    def cmd_rcv(self, reg):
        if self.get_value(reg) != 0:
            self.terminated = True
        self.position += 1

    def cmd_jgz(self, reg, value):
        if self.get_value(reg) > 0:
            self.position += value
        else:
            self.position += 1

    def exec_cmd(self):
        """Execute one command pointed by self.position"""
        if 0 <= self.position < len(self.programm):
            instruction = self.programm[self.position]
            cmd, *arg = instruction.split(" ")
            match cmd:
                case "snd":
                    self.cmd_snd(self.get_value(arg[0]))
                case "set":
                    self.cmd_set(arg[0], self.get_value(arg[1]))
                case "add":
                    self.cmd_add(arg[0], self.get_value(arg[1]))
                case "mul":
                    self.cmd_mul(arg[0], self.get_value(arg[1]))
                case "mod":
                    self.cmd_mod(arg[0], self.get_value(arg[1]))
                case "rcv":
                    self.cmd_rcv(arg[0])
                case "jgz":
                    self.cmd_jgz(arg[0], self.get_value(arg[1]))

        else:  # terminate if out of programm
            self.terminated = True

    def get_first_recovered(self) -> int:
        """Get the first recovered frequency"""
        return self.sound_freq

    def run(self) -> int:
        """Run program until terminated"""
        self.terminated = False
        while not self.terminated:
            self.exec_cmd()
            # print(self)
        return self.sound_freq


class SoundCard2(SoundCard):
    """Soundcard from the second part"""

    def __init__(self, program_id: int, input_queue: queues.Queue[int], output_queue: queues.Queue[int], timeout=2):
        super().__init__()
        self.program_id: int = program_id
        self.registers["p"] = self.program_id
        self.input_queue: queues.Queue[int] = input_queue
        self.output_queue: queues.Queue[int] = output_queue
        self.timeout = timeout

    def get_name(self):
        """Get name of the process (for debugging)"""
        return f"{type(self).__name__}_{self.program_id}"

    @override
    def cmd_snd(self, value):
        self.output_queue.put(value)
        self.counter += 1
        self.position += 1

    @override
    def cmd_rcv(self, reg):
        value = self.input_queue.get(timeout=self.timeout)
        self[reg] = value
        self.position += 1

    @override
    def run(self) -> int:
        self.terminated = False
        while not self.terminated:
            try:
                self.exec_cmd()
            except Empty:  # queue.get() emmites exeption on timeout -> deadlock
                self.terminated = True
        return self.counter


def part_1(program) -> int:
    snd_card = SoundCard()
    snd_card.load(program)
    snd_card.run()
    return snd_card.get_first_recovered()


def part_2(program, timeout=2) -> int:
    queue0: queues.Queue[int] = Queue()
    queue1: queues.Queue[int] = Queue()
    worker0 = SoundCard2(0, queue0, queue1, timeout)
    worker0.load(program)

    worker1 = SoundCard2(1, queue1, queue0, timeout)
    worker1.load(program)

    with futures.ThreadPoolExecutor() as executor:
        future0 = executor.submit(worker0.run)
        future1 = executor.submit(worker1.run)
    _ = future0.result()
    res_1 = future1.result()
    return res_1


def main():

    file_name = r"puzzles/day18.txt"
    with open(file_name, encoding="utf-8") as file:
        program = [line.strip() for line in file.readlines()]

    res_1 = part_1(program)
    print(f"(Part_1) The value of the first recovered frequency is {res_1}")

    res_2 = part_2(program, timeout=2)
    print(f"(Part_2) Program 1 send a value {res_2} times.")


if __name__ == "__main__":
    main()
