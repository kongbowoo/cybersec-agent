from collections.abc import Iterable

def aggregate(records: Iterable[tuple[str, int]]) -> dict[str, int]:
    """Sum non-negative byte counts by non-empty target identifier."""
    totals: dict[str, int] = {}
    for record in records:
        if not isinstance(record, tuple) or len(record) != 2:
            raise TypeError("each record must be a (target, size) tuple")
        target, size = record
        if not isinstance(target, str) or not target:
            raise ValueError("target must be a non-empty string")
        if type(size) is not int:
            raise TypeError("size must be an integer")
        if size < 0:
            raise ValueError("negative size")
        totals[target] = totals.get(target, 0) + size
    return totals

if __name__ == "__main__":
    print(aggregate([("192.0.2.1", 100), ("192.0.2.1", 200)]))
