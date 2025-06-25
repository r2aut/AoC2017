"""Day 13: Packet Scanners"""

from dataclasses import dataclass
from enum import Enum
from typing import Optional
from math import lcm


class Movement(Enum):
    UP = 0
    DOWN = 1


@dataclass
class Layer:
    area_range: int
    scanner_pos: int
    movement_dir: Movement

    def __repr__(self) -> str:
        return f"[{self.scanner_pos}]"


class Firewall:
    def __init__(self, data: dict[int, int]) -> None:
        self.layers: dict[int, Layer] = {}
        for depth, area_range in data.items():
            self.layers[depth] = Layer(area_range, 0, Movement.DOWN)

    def __len__(self) -> int:
        return max(self.layers.keys()) + 1

    def __repr__(self) -> str:
        layer_str = ""
        for depth in range(len(self)):
            layer = self.layers.get(depth)
            if layer:
                layer_str += repr(layer)
            else:
                layer_str += "..."
        return layer_str


def get_caught(firewall, time: int, depth: int) -> Optional[bool]:
    """Check will the packet been cought in exact depth in exact time"""

    layer = firewall.layers.get(depth)
    if layer:
        pos = time % ((layer.area_range - 1) * 2)
        return pos == 0
    else:
        return False


def check_fine(firewall) -> int:
    """Check what fine is got for packet with no delay"""
    result = 0
    for depth, layer in firewall.layers.items():
        time_at_layer = depth
        if get_caught(firewall, time_at_layer, depth):
            result += depth * layer.area_range
    return result


def check_packet(firewall, delay: int) -> bool:
    """Check how safe packet moves through firewall with exact delay"""
    for depth in firewall.layers:
        time_at_layer = delay + depth
        if get_caught(firewall, time_at_layer, depth):
            return False
    return True


def get_safe_delay(firewall) -> Optional[int]:
    """Calculate safe delay for the firewall if exists"""

    # calc max delay to repeat configuration
    depthes = [(d.area_range - 1) * 2 for d in firewall.layers.values()]
    max_delay = lcm(*depthes)

    # check for delays is it safe? stop at first success.
    result = None
    for t in range(max_delay):
        if check_packet(firewall, t):
            result = t
            break

    return result


def read_data(file) -> dict[int, int]:
    result: dict[int, int] = {}
    for line in file.readlines():
        layer_depth, area_range = line.strip().split(":")
        result[int(layer_depth)] = int(area_range)
    return result


def main():
    with open("puzzles/day13.txt", encoding="utf-8") as file:
        data = read_data(file)
    firewall = Firewall(data)

    res1 = check_fine(firewall)
    print(f"(Part One) The severity of the whole trip is {res1}")

    res2 = get_safe_delay(firewall)
    print(f"(Part Two) The fewest number of picoseconds is {res2}")


if __name__ == "__main__":
    main()
