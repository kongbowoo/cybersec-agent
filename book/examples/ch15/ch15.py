import json
from ipaddress import ip_address

def dispatch(name: str, raw: str, allowed: set[str], budget: int) -> dict:
    """Execute one simulated read-only tool call after local policy checks."""
    if not isinstance(name, str):
        raise TypeError("tool name must be a string")
    if type(budget) is not int:
        raise TypeError("budget must be an integer")
    if budget <= 0:
        raise ValueError("budget exhausted")
    if name != "read_telemetry":
        raise PermissionError("unknown tool")
    if not isinstance(raw, str):
        raise TypeError("arguments must be a JSON string")
    if len(raw.encode("utf-8")) > 1024:
        raise ValueError("arguments too large")
    if not isinstance(allowed, set) or any(not isinstance(item, str) for item in allowed):
        raise TypeError("allowed targets must be a set of IP strings")
    try:
        args = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError("invalid JSON arguments") from exc
    if not isinstance(args, dict) or set(args) != {"target"} or not isinstance(args["target"], str):
        raise ValueError("invalid arguments")
    target = str(ip_address(args["target"]))
    normalized_allowed = {str(ip_address(item)) for item in allowed}
    if target not in normalized_allowed:
        raise PermissionError("target denied")
    return {
        "target": target,
        "pps": 1200,
        "source": "simulated",
        "remaining": budget - 1,
    }

if __name__ == "__main__":
    print(dispatch("read_telemetry", '{"target":"192.0.2.1"}', {"192.0.2.1"}, 1))
