from ipaddress import ip_address
from collections.abc import Callable

def run(target: str, allowed: set[str], fetch: Callable[[str], dict],
        budget: int = 1) -> dict:
    if type(budget) is not int or budget < 0:
        raise ValueError("budget must be a non-negative integer")
    normalized_allowed = {str(ip_address(item)) for item in allowed}
    normalized_target = str(ip_address(target))
    if normalized_target not in normalized_allowed:
        raise PermissionError(normalized_target)
    if budget == 0:
        return {"status": "budget_exhausted", "evidence": []}

    data = fetch(normalized_target)
    if not isinstance(data, dict):
        raise TypeError("fetch must return a dictionary")
    required = {"pps", "baseline", "source"}
    if not required.issubset(data):
        raise ValueError("telemetry is missing required fields")
    pps, baseline, source = data["pps"], data["baseline"], data["source"]
    if type(pps) is not int or type(baseline) is not int:
        raise TypeError("pps and baseline must be integers")
    if pps < 0 or baseline <= 0:
        raise ValueError("invalid telemetry")
    if not isinstance(source, str) or not source:
        raise ValueError("source must be a non-empty string")
    return {
        "status": "review" if pps / baseline >= 10 else "no_threshold_hit",
        "evidence": [{
            "target": normalized_target,
            "pps": pps,
            "baseline": baseline,
            "source": source,
        }],
    }

def simulated(target: str) -> dict:
    return {"pps": 1200, "baseline": 100, "source": "simulated"}

if __name__ == "__main__":
    print(run("192.0.2.1", {"192.0.2.1"}, simulated))
