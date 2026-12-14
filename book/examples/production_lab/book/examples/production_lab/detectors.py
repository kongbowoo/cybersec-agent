"""Deterministic offline detectors; inputs are supplied test records, not live traffic."""
from collections import Counter

def dns_rsl_features(names: list[str], zone: str, whitelist: set[str] | None = None) -> dict:
    if not isinstance(names, list) or len(names) > 100_000:
        raise ValueError("invalid or oversized DNS sample")
    zone = zone.lower().rstrip(".")
    if not zone or "." not in zone:
        raise ValueError("zone must be a fully qualified domain")
    allowed = {x.lower().rstrip(".") for x in (whitelist or set())}
    selected = []
    for raw in names:
        if not isinstance(raw, str) or len(raw) > 253:
            raise ValueError("invalid query name")
        name = raw.lower().rstrip(".")
        if name == zone or name.endswith("." + zone):
            if name not in allowed:
                selected.append(name)
    counts = Counter(selected)
    total, unique = len(selected), len(counts)
    return {"zone": zone, "total_queries": total, "unique_fqdns": unique,
            "unique_ratio": unique / total if total else 0.0,
            "top_names": counts.most_common(5),
            "evidence_scope": "request-side sample only"}

def ddos_features(pps: int, baseline_pps: int, cpu_percent: float,
                  drop_pps: int = 0) -> dict:
    for value in (pps, baseline_pps, drop_pps):
        if type(value) is not int or value < 0:
            raise ValueError("packet rates must be non-negative integers")
    if type(cpu_percent) not in (int, float) or not 0 <= cpu_percent <= 100:
        raise ValueError("CPU percentage must be between 0 and 100")
    if baseline_pps <= 0 or drop_pps > pps:
        raise ValueError("invalid baseline or drop counter")
    ratio = pps / baseline_pps
    return {"pps": pps, "baseline_pps": baseline_pps, "ratio": ratio,
            "cpu_percent": float(cpu_percent), "drop_pps": drop_pps,
            "status": "review" if ratio >= 5 or cpu_percent >= 85 else "observe",
            "conclusion": "heuristic only; requires corroborating evidence"}

def pcap_csv_summary(rows: list[dict]) -> dict:
    if not isinstance(rows, list) or len(rows) > 1_000_000:
        raise ValueError("invalid or oversized packet summary")
    counts = Counter()
    total_bytes = 0
    for row in rows:
        proto = row.get("protocol")
        size = row.get("bytes")
        if not isinstance(proto, str) or len(proto) > 16:
            raise ValueError("invalid protocol")
        if type(size) is not int or size < 0:
            raise ValueError("invalid byte count")
        counts[proto.upper()] += 1
        total_bytes += size
    return {"packets": len(rows), "bytes": total_bytes,
            "protocols": dict(counts), "source": "offline CSV summary"}
