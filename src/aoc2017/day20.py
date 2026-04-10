"""Day 20: Particle Swarm."""

import re
from pathlib import Path
from typing import TYPE_CHECKING

from rich.console import Console
from rich.progress import Progress

from aoc2017.common import P1, P2, stopwatch

if TYPE_CHECKING:
    from io import TextIOBase


class Particle:
    def __init__(self, number: int, position: list[int], velocity: list[int], acceleration: list[int]) -> None:
        self.number: int = number
        self.position: list[int] = position
        self.velocity: list[int] = velocity
        self.acceleration: list[int] = acceleration

    def __repr__(self) -> str:
        return f"n:{self.number} p:{self.position!r} v:{self.velocity!r} a:{self.acceleration!r} d:{self.distance()}"

    def __lt__(self, other: Particle) -> bool:
        return self.distance() < other.distance()

    def move(self, ticks: int = 1) -> None:
        for _ in range(ticks):
            for d in range(3):
                self.velocity[d] += self.acceleration[d]
                self.position[d] += self.velocity[d]

    def distance(self) -> int:
        return sum(abs(p) for p in self.position)


class Swarm:
    def __init__(self) -> None:
        self.particles: list[Particle] = []
        self.tick: int = 0

    def __str__(self) -> str:
        result = ""
        for particle in self.particles:
            result += str(particle) + "\n"
        return result

    def __len__(self) -> int:
        return len(self.particles)

    def _check_collisions(self) -> None:

        # create space with coordinates and list of particles
        space: dict[tuple[int, ...], list[Particle]] = {}

        # put all particles to their positions in space
        for p in self.particles:
            space.setdefault(tuple(p.position), []).append(p)

        # delete all particles that occupy the same position
        for particles in space.values():
            if len(particles) > 1:
                for particle in particles:
                    self.particles.remove(particle)

    def append(self, particle: Particle) -> None:
        self.particles.append(particle)

    def move(self, ticks: int = 1, *, allow_collisions: bool = True, progress: Progress | None = None, message: str = "Working...") -> None:

        if progress:
            progress_task = progress.add_task(message, total=ticks)

        for _ in range(ticks):
            for particle in self.particles:
                particle.move()
            if not allow_collisions:
                self._check_collisions()
            self.tick += 1
            if progress:
                progress.update(progress_task, advance=1)

        if progress:
            progress.remove_task(progress_task)

    def nearest_particle(self) -> Particle:
        return min(self.particles)


def read_swarm(file: TextIOBase) -> Swarm:
    pattern = r"<\s*(-?\d+),\s*(-?\d+),\s*(-?\d+)>"
    swarm: Swarm = Swarm()

    for num, line in enumerate(file):
        coincidences = re.findall(pattern, line)
        if len(coincidences) == 3:  # noqa: PLR2004
            coinc_it = iter(coincidences)
            pos = [int(p) for p in next(coinc_it)]
            vel = [int(v) for v in next(coinc_it)]
            acc = [int(a) for a in next(coinc_it)]
            particle = Particle(num, pos, vel, acc)
            swarm.append(particle)
        else:
            mess = f"Wrong input data in line {num}: {line}"
            raise ValueError(mess)
    return swarm


@stopwatch
def main() -> None:
    file_name = r"puzzles/day20.txt"

    progress = Progress()
    progress.start()

    # Part One
    with Path(file_name).open(encoding="utf-8") as file:
        swarm = read_swarm(file)
        swarm.move(10000, progress=progress, message="Part One...")
        nearest = swarm.nearest_particle()
        res_1 = nearest.number

    # Part Two
    with Path(file_name).open(encoding="utf-8") as file:
        swarm = read_swarm(file)
        swarm.move(10000, allow_collisions=False, progress=progress, message="Part Two...")
        res_2 = len(swarm)

    progress.stop()

    con = Console()
    con.print(f"{P1} = [green]{res_1}[/green]")
    con.print(f"{P2} = [green]{res_2}[/green]")


if __name__ == "__main__":
    main()
