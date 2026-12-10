import asyncio

async def lookup(name: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return name

async def batch(items: list[tuple[str,float]], limit: int = 2,
                timeout: float = .1) -> list[str]:
    if limit <= 0 or timeout <= 0:
        raise ValueError("invalid limits")
    sem = asyncio.Semaphore(limit)
    async def one(name: str, delay: float) -> str:
        async with sem:
            try:
                return await asyncio.wait_for(lookup(name,delay),timeout)
            except TimeoutError:
                return "timeout"
    return await asyncio.gather(*(one(n,d) for n,d in items))

if __name__ == "__main__":
    print(asyncio.run(batch([("a",0),("b",.2)])))
