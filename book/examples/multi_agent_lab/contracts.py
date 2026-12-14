"""Typed contracts shared by the offline multi-agent teaching lab."""
from dataclasses import dataclass
from ipaddress import ip_address
from typing import Any

ALLOWED_OPERATIONS = {"read_telemetry", "lookup_intel", "retrieve_knowledge"}

@dataclass(frozen=True)
class TaskEnvelope:
    task_id: str
    correlation_id: str
    target: str
    operation: str
    requester: str = "supervisor"
    schema_version: int = 1

    def validate(self) -> None:
        for name, value in (("task_id", self.task_id),
                            ("correlation_id", self.correlation_id),
                            ("requester", self.requester)):
            if not isinstance(value, str) or not value.strip() or len(value) > 128:
                raise ValueError(f"invalid {name}")
        if self.schema_version != 1:
            raise ValueError("unsupported schema version")
        if self.operation not in ALLOWED_OPERATIONS:
            raise PermissionError("operation is not allowed")
        try:
            ip_address(self.target)
        except ValueError as exc:
            raise ValueError("target must be a valid IP address in this lab") from exc

@dataclass(frozen=True)
class Evidence:
    evidence_id: str
    source: str
    kind: str
    data: dict[str, Any]

    def validate(self) -> None:
        if not self.evidence_id or not self.source or not self.kind:
            raise ValueError("evidence identity and provenance are required")
        if not isinstance(self.data, dict):
            raise TypeError("evidence data must be a dictionary")

@dataclass(frozen=True)
class WorkerResult:
    task_id: str
    correlation_id: str
    worker: str
    status: str
    evidence: tuple[Evidence, ...] = ()
    error: str | None = None

    def validate_for(self, task: TaskEnvelope) -> None:
        if self.task_id != task.task_id or self.correlation_id != task.correlation_id:
            raise ValueError("result correlation mismatch")
        if self.status not in {"ok", "partial", "timeout", "error", "denied"}:
            raise ValueError("invalid result status")
        for item in self.evidence:
            item.validate()
