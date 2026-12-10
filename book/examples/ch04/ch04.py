from collections.abc import Callable

class Registry:
    def __init__(self) -> None:
        self.tools: dict[str, tuple[str, Callable[[], dict]]] = {}

    def register(self, name: str, scope: str, fn: Callable[[], dict]) -> None:
        if name in self.tools:
            raise ValueError("duplicate tool")
        self.tools[name] = (scope, fn)

    def call(self, name: str, scopes: set[str]) -> dict:
        if name not in self.tools:
            raise KeyError(name)
        scope, fn = self.tools[name]
        if scope not in scopes:
            raise PermissionError(name)
        return fn()

def demo() -> Registry:
    r = Registry()
    r.register("telemetry","traffic:read",lambda: {"pps":1200})
    return r

if __name__ == "__main__":
    print(demo().call("telemetry",{"traffic:read"}))
