"""Bounded asynchronous execution with explicit timeout and error states."""
import asyncio
from collections.abc import Awaitable, Callable

async def run_bounded(jobs: dict[str, Callable[[], Awaitable[dict]]],
                      timeout_seconds: float = 0.5,
                      max_concurrency: int = 2) -> dict[str, dict]:
    if timeout_seconds <= 0 or max_concurrency < 1:
        raise ValueError("timeout and concurrency must be positive")
    semaphore = asyncio.Semaphore(max_concurrency)

    async def execute(name: str, job: Callable[[], Awaitable[dict]]) -> tuple[str, dict]:
        async with semaphore:
            try:
                value = await asyncio.wait_for(job(), timeout=timeout_seconds)
                if not isinstance(value, dict):
                    raise TypeError("worker result must be a dictionary")
                return name, {"status": "ok", "data": value}
            except TimeoutError:
                return name, {"status": "timeout", "data": None}
            except Exception as exc:
                return name, {"status": "error", "data": None,
                              "error": type(exc).__name__}

    pairs = await asyncio.gather(*(execute(name, job) for name, job in jobs.items()))
    return dict(pairs)
