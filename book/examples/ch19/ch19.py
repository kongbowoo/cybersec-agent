from ipaddress import ip_address
from collections.abc import Callable

class Tools:
    def __init__(self):
        self.registry: dict[str, tuple[str, Callable]] = {}

    def register(self, name, scope, fn):
        if name in self.registry:
            raise ValueError("duplicate tool")
        self.registry[name] = (scope,fn)

    def execute(self, name, args, scopes, allowed):
        if name not in self.registry:
            raise PermissionError("unknown tool")
        scope, fn = self.registry[name]
        if scope not in scopes:
            raise PermissionError("scope denied")
        if not isinstance(args,dict) or set(args) != {"target"} or not isinstance(args["target"],str):
            raise ValueError("invalid arguments")
        target = str(ip_address(args["target"]))
        if target not in allowed:
            raise PermissionError("target denied")
        return fn(target)

def demo():
    t = Tools()
    t.register("read","traffic:read",lambda target: {"target":target,"pps":1200})
    return t

if __name__ == "__main__":
    print(demo().execute("read",{"target":"192.0.2.1"},{"traffic:read"},{"192.0.2.1"}))
