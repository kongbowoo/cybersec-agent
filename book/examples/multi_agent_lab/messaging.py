"""In-memory task message contract, correlation and idempotency demonstration."""
from dataclasses import dataclass
from contracts import TaskEnvelope, WorkerResult

@dataclass
class MessageBus:
    _results: dict[str, WorkerResult]

    def __init__(self):
        self._results = {}

    def publish_result(self, task: TaskEnvelope, result: WorkerResult) -> bool:
        task.validate()
        result.validate_for(task)
        if task.task_id in self._results:
            existing = self._results[task.task_id]
            if existing != result:
                raise ValueError("conflicting duplicate result")
            return False
        self._results[task.task_id] = result
        return True

    def receive_result(self, task: TaskEnvelope) -> WorkerResult:
        task.validate()
        try:
            result = self._results[task.task_id]
        except KeyError as exc:
            raise LookupError("result not available") from exc
        result.validate_for(task)
        return result
