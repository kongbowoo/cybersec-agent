from dataclasses import dataclass
from hashlib import sha256
import json

@dataclass
class Task:
    proposal: str
    task_id: str = "task-demo"
    version: int = 1
    state: str = "pending"

    def __post_init__(self) -> None:
        if not isinstance(self.proposal, str) or not self.proposal.strip():
            raise ValueError("proposal must be a non-empty string")
        if not isinstance(self.task_id, str) or not self.task_id:
            raise ValueError("task_id must be a non-empty string")

    def digest(self) -> str:
        payload = json.dumps(
            {"task_id": self.task_id, "version": self.version, "proposal": self.proposal},
            ensure_ascii=False, sort_keys=True, separators=(",", ":"),
        )
        return sha256(payload.encode("utf-8")).hexdigest()

    def approve(self, expected_digest: str, expected_version: int,
                authorized: bool) -> None:
        # 'authorized' is a trusted result supplied by the application in this demo,
        # never a value taken from the model or an untrusted request.
        if authorized is not True:
            raise PermissionError("reviewer not authorized")
        if self.state != "pending":
            raise ValueError("task is not pending")
        if type(expected_version) is not int or expected_version != self.version:
            raise ValueError("stale approval version")
        if expected_digest != self.digest():
            raise ValueError("stale approval digest")
        self.state = "approved"

    def revise(self, proposal: str) -> None:
        if not isinstance(proposal, str) or not proposal.strip():
            raise ValueError("proposal must be a non-empty string")
        self.proposal = proposal
        self.version += 1
        self.state = "pending"

if __name__ == "__main__":
    task = Task("review simulated telemetry")
    task.approve(task.digest(), task.version, authorized=True)
    print({"state": task.state, "version": task.version})
