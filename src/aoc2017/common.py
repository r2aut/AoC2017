"""Common files for AoC2017."""

import functools
import time
from typing import TYPE_CHECKING

from rich.console import Console

if TYPE_CHECKING:
    from collections.abc import Callable

P1 = "[blue]Part One[/blue]"
P2 = "[blue]Part Two[/blue]"


def stopwatch(func: Callable) -> Callable:
    """Measure execution time (decorator)."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):  # noqa: ANN002, ANN003, ANN202
        t0 = time.perf_counter()
        result = func(*args, **kwargs)
        t_res = time.perf_counter() - t0
        c = Console()
        c.print(f"[magenta]{t_res:.6f} sec for {func.__name__}[/magenta]")  # ty:ignore[unresolved-attribute]
        return result

    return wrapper
