from functools import wraps
from typing import Callable, ParamSpec, TypeVar, Iterator
from time import perf_counter

P = ParamSpec("P")
R = TypeVar("R")

def timed(fn: Callable[P, R]) -> Callable[P, R]:
    """Measure synchronous function duration and preserve its metadata."""
    @wraps(fn)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start = perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            print(f"{fn.__name__}: {perf_counter() - start:.6f}s")
    return wrapper

@timed
def count(values: Iterator[int]) -> int:
    return sum(1 for value in values if value >= 100)

def samples() -> Iterator[int]:
    yield from (50, 100, 200)

if __name__ == "__main__":
    print(count(samples()))
