import math
from numbers import Real
from typing import Callable, Any

def _number(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be a real number")
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    return float(value)

def react(read: Callable[[], Real], baseline: Callable[[], Real | None],
          threshold: float = 10) -> dict:
    """A deterministic ReAct-style read -> observe -> decide demonstration."""
    if not callable(read) or not callable(baseline):
        raise TypeError("read and baseline must be callable")
    threshold_value = _number(threshold, "threshold")
    if threshold_value <= 0:
        raise ValueError("threshold must be positive")

    current = _number(read(), "current PPS")
    history = [{"action": "read_telemetry", "current_pps": current}]
    if current < 0:
        raise ValueError("current PPS cannot be negative")
    if current == 0:
        return {"status": "no_traffic_observed", "history": history}

    baseline_raw = baseline()
    if baseline_raw is None:
        return {"status": "unknown", "history": history, "reason": "baseline unavailable"}
    reference = _number(baseline_raw, "baseline PPS")
    if reference <= 0:
        return {"status": "unknown", "history": history, "reason": "baseline must be positive"}

    ratio = current / reference
    history.append({"action": "read_baseline", "baseline_pps": reference})
    history.append({"action": "compare", "ratio": ratio, "threshold": threshold_value})
    return {"status": "review" if ratio >= threshold_value else "no_threshold_hit",
            "ratio": ratio, "history": history}

if __name__ == "__main__":
    print(react(lambda: 1200, lambda: 100))
