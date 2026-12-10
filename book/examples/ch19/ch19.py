import re
from collections.abc import Callable
from copy import deepcopy
from ipaddress import ip_address
from typing import Any

TOOL_NAME = re.compile(r"^[a-z][a-z0-9_]{1,63}$")

class Tools:
    """Small allowlisted tool registry; model input never defines executable code."""
    def __init__(self) -> None:
        self.registry: dict[str, tuple[str, Callable[[str], dict[str, Any]]]] = {}

    def register(self, name: str, scope: str, fn: Callable[[str], dict[str, Any]]) -> None:
        if not isinstance(name, str) or not TOOL_NAME.fullmatch(name):
            raise ValueError("invalid tool name")
        if not isinstance(scope, str) or not scope:
            raise ValueError("scope must be a non-empty string")
        if not callable(fn):
            raise TypeError("tool implementation must be callable")
        if name in self.registry:
            raise ValueError("duplicate tool")
        self.registry[name] = (scope, fn)

    def execute(self, name: str, args: Any, scopes: set[str],
                allowed: set[str]) -> dict[str, Any]:
        if not isinstance(name, str) or name not in self.registry:
            raise PermissionError("unknown tool")
        if not isinstance(scopes, set) or not isinstance(allowed, set):
            raise TypeError("scopes and allowed targets must be sets")
        scope, fn = self.registry[name]
        if scope not in scopes:
            raise PermissionError("scope denied")
        if not isinstance(args, dict) or set(args) != {"target"} or not isinstance(args["target"], str):
            raise ValueError("invalid arguments")
        target = str(ip_address(args["target"]))
        normalized_allowed = {str(ip_address(item)) for item in allowed}
        if target not in normalized_allowed:
            raise PermissionError("target denied")
        result = fn(target)
        if not isinstance(result, dict):
            raise TypeError("tool must return a dictionary")
        return deepcopy(result)

def demo() -> Tools:
    tools = Tools()
    tools.register("read_telemetry", "traffic:read",
                   lambda target: {"target": target, "pps": 1200, "source": "simulated"})
    return tools

if __name__ == "__main__":
    print(demo().execute("read_telemetry", {"target": "192.0.2.1"},
                         {"traffic:read"}, {"192.0.2.1"}))
