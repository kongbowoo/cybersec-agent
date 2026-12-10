from collections.abc import Callable

class Registry:
    """Registry whose access policy is supplied by trusted application setup."""

    def __init__(self, permissions: dict[str, set[str]]) -> None:
        self._permissions = {principal: frozenset(scopes)
                             for principal, scopes in permissions.items()}
        self._tools: dict[str, tuple[str, Callable[[], dict]]] = {}

    def register(self, name: str, scope: str, fn: Callable[[], dict]) -> None:
        if not name or not scope or not callable(fn):
            raise ValueError("name, scope and callable function are required")
        if name in self._tools:
            raise ValueError("duplicate tool")
        self._tools[name] = (scope, fn)

    def call(self, name: str, principal: str) -> dict:
        if name not in self._tools:
            raise KeyError(name)
        if principal not in self._permissions:
            raise PermissionError("unknown principal")
        scope, fn = self._tools[name]
        if scope not in self._permissions[principal]:
            raise PermissionError("scope denied")
        return fn()

def demo() -> Registry:
    r = Registry({"analyst": {"traffic:read"}})
    r.register("telemetry", "traffic:read", lambda: {"pps": 1200})
    return r

if __name__ == "__main__":
    print(demo().call("telemetry", "analyst"))
