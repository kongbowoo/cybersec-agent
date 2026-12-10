import asyncio

async def lookup(name: str, delay: float) -> str:
    if not isinstance(name, str) or not name:
        raise ValueError("name must be a non-empty string")
    if isinstance(delay, bool) or not isinstance(delay, (int, float)) or delay < 0:
        raise ValueError("delay must be a non-negative number")
    await asyncio.sleep(delay)
    return name

async def batch(items: list[tuple[str, float]], limit: int = 2,
                timeout: float = 0.1) -> list[str]:
    if type(limit) is not int or limit <= 0:
        raise ValueError("limit must be a positive integer")
    if isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or timeout <= 0:
        raise ValueError("timeout must be a positive number")
    if not isinstance(items, list):
        raise TypeError("items must be a list")
    sem = asyncio.Semaphore(limit)

    async def one(name: str, delay: float) -> str:
        async with sem:
            try:
                return await asyncio.wait_for(lookup(name, delay), timeout)
            except TimeoutError:
                return "timeout"

    return await asyncio.gather(*(one(name, delay) for name, delay in items))

if __name__ == "__main__":
    print(asyncio.run(batch([("a", 0), ("b", 0.2)])))
