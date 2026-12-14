"""Minimal application-layer controls for the graduation lab."""
from dataclasses import dataclass
from ipaddress import ip_address
from time import monotonic

@dataclass(frozen=True)
class Principal:
    subject: str
    tenant_id: str
    scopes: frozenset[str]

@dataclass(frozen=True)
class ToolRequest:
    request_id: str
    tenant_id: str
    tool: str
    arguments: dict

class ToolGateway:
    def __init__(self, tools: dict, target_allowlist: set[str], max_calls: int = 10):
        self.tools = dict(tools)
        self.targets = {str(ip_address(x)) for x in target_allowlist}
        if type(max_calls) is not int or max_calls < 1:
            raise ValueError("max_calls must be positive")
        self.remaining = max_calls
        self.audit = []

    def invoke(self, principal: Principal, request: ToolRequest):
        if not principal.subject or not principal.tenant_id:
            raise PermissionError("invalid principal")
        if request.tenant_id != principal.tenant_id:
            raise PermissionError("tenant mismatch")
        if request.tool not in self.tools:
            raise PermissionError("tool not allowlisted")
        if request.tool not in principal.scopes:
            raise PermissionError("scope denied")
        if request.tool in {"traffic.read", "ddos.read"}:
            target = str(ip_address(request.arguments.get("target", "")))
            if target not in self.targets:
                raise PermissionError("target outside authorized scope")
        if self.remaining <= 0:
            raise RuntimeError("tool budget exhausted")
        self.remaining -= 1
        started = monotonic()
        try:
            result = self.tools[request.tool](**request.arguments)
            if not isinstance(result, dict):
                raise TypeError("tool must return a dictionary")
            self.audit.append({"request_id": request.request_id,
                               "tenant_id": request.tenant_id,
                               "tool": request.tool, "status": "ok",
                               "duration_ms": (monotonic()-started)*1000})
            return result
        except Exception as exc:
            self.audit.append({"request_id": request.request_id,
                               "tenant_id": request.tenant_id,
                               "tool": request.tool, "status": "error",
                               "error_type": type(exc).__name__})
            raise
