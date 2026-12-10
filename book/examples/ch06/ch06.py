from collections.abc import Iterable

def aggregate(records: Iterable[tuple[str, int]]) -> dict[str, int]:
    totals: dict[str, int] = {}
    for target, size in records:
        if size < 0:
            raise ValueError("negative size")
        totals[target] = totals.get(target, 0) + size
    return totals

if __name__ == "__main__":
    print(aggregate([("192.0.2.1",100),("192.0.2.1",200)]))
