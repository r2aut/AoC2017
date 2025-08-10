"""Day 20: Particle Swarm"""

from typing import Dict, List, Tuple
import re
from rich.progress import Progress


class Particle:
    def __init__(self, number, position: List[int], velocity: List[int], acceleration: List[int]):
        self.number: int = number
        self.position: List[int] = position
        self.velocity: List[int] = velocity
        self.acceleration: List[int] = acceleration

    def __repr__(self):
        return f"n:{self.number} p:{self.position!r} v:{self.velocity!r} a:{self.acceleration!r} d:{self.distance()}"

    def __lt__(self, other) -> bool:
        return self.distance() < other.distance()

    def move(self, ticks=1):
        for _ in range(ticks):
            for d in range(3):
                self.velocity[d] += self.acceleration[d]
                self.position[d] += self.velocity[d]

    def distance(self) -> int:
        return sum(abs(p) for p in self.position)


class Swarm:
    def __init__(self):
        self.particles: List[Particle] = []
        self.tick: int = 0

    def __str__(self):
        result = ""
        for particle in self.particles:
            result += str(particle) + "\n"
        return result

    def __len__(self) -> int:
        return len(self.particles)

    def _check_collisions(self):

        # create space with coordinates and list of particles
        space: Dict[Tuple[int, ...], List[Particle]] = {}

        # put all particles to their positions in space
        for p in self.particles:
            space.setdefault(tuple(p.position), []).append(p)

        # delete all particles that occupy the same position
        for particles in space.values():
            if len(particles) > 1:
                for particle in particles:
                    self.particles.remove(particle)

    def append(self, particle: Particle):
        self.particles.append(particle)

    def move(self, ticks=1, allow_collisions=True, progress=None):

        if progress:
            progress_task = progress.add_task("Working...", total=ticks)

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


def read_swarm(file) -> Swarm:
    pattern = r"<\s*(-?\d+),\s*(-?\d+),\s*(-?\d+)>"
    swarm: Swarm = Swarm()

    for num, line in enumerate(file):
        coincidences = re.findall(pattern, line)
        if len(coincidences) == 3:
            coinc_it = iter(coincidences)
            pos = [int(p) for p in next(coinc_it)]
            vel = [int(v) for v in next(coinc_it)]
            acc = [int(a) for a in next(coinc_it)]
            particle = Particle(num, pos, vel, acc)
            swarm.append(particle)
        else:
            print(f"Wrong input data in line {num}: {line}")
    return swarm


def main():
    file_name = r"puzzles/day20.txt"

    progress = Progress()
    progress.start()

    # Part One
    with open(file_name, encoding="utf-8") as file:
        swarm = read_swarm(file)
        swarm.move(10000, progress=progress)
        nearest = swarm.nearest_particle()
        print(f"(Part One) Particle number {nearest.number} will stay closest to position <0,0,0>.")

    # Part Two
    with open(file_name, encoding="utf-8") as file:
        swarm = read_swarm(file)
        swarm.move(10000, allow_collisions=False, progress=progress)
        print(f"(Part Two) {len(swarm)} particles are left.")

    progress.stop()


if __name__ == "__main__":
    main()
