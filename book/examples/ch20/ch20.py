from dataclasses import dataclass
from hashlib import sha256

@dataclass
class Task:
    proposal: str
    state: str = "pending"

    def digest(self) -> str:
        return sha256(self.proposal.encode()).hexdigest()

    def approve(self, expected: str, authorized: bool) -> None:
        if not authorized:
            raise PermissionError("reviewer denied")
        if self.state != "pending" or expected != self.digest():
            raise ValueError("stale approval")
        self.state = "approved"

    def revise(self, proposal: str) -> None:
        self.proposal = proposal
        self.state = "pending"

if __name__ == "__main__":
    task = Task("review simulated telemetry")
    task.approve(task.digest(),True)
    print(task.state)
