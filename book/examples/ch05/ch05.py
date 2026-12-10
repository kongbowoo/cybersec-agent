from ipaddress import ip_address
from collections.abc import Callable

def run(target: str, allowed: set[str], fetch: Callable[[str], dict],
        budget: int = 1) -> dict:
    target = str(ip_address(target))
    if target not in allowed:
        raise PermissionError(target)
    if budget < 1:
        return {"status":"budget_exhausted","evidence":[]}
    data = fetch(target)
    pps, baseline = data["pps"], data["baseline"]
    if pps < 0 or baseline <= 0:
        raise ValueError("invalid telemetry")
    return {"status":"review" if pps/baseline >= 10 else "no_threshold_hit",
            "evidence":[{"target":target,"pps":pps,"baseline":baseline,
                         "source":data["source"]}]}

def simulated(target: str) -> dict:
    return {"pps":1200,"baseline":100,"source":"simulated"}

if __name__ == "__main__":
    print(run("192.0.2.1",{"192.0.2.1"},simulated))
