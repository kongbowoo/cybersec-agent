import json
from ipaddress import ip_address

def dispatch(name: str, raw: str, allowed: set[str], budget: int) -> dict:
    if budget <= 0:
        raise ValueError("budget exhausted")
    if name != "read_telemetry":
        raise PermissionError("unknown tool")
    if len(raw.encode("utf-8")) > 1024:
        raise ValueError("arguments too large")
    args = json.loads(raw)
    if not isinstance(args,dict) or set(args) != {"target"} or not isinstance(args["target"],str):
        raise ValueError("invalid arguments")
    target = str(ip_address(args["target"]))
    if target not in allowed:
        raise PermissionError("target denied")
    return {"target":target,"pps":1200,"source":"simulated","remaining":budget-1}

if __name__ == "__main__":
    print(dispatch("read_telemetry",'{"target":"192.0.2.1"}',{"192.0.2.1"},1))
