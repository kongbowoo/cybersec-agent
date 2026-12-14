"""Allowlisted task routing with call budgets and duplicate task protection."""
from contracts import TaskEnvelope, WorkerResult

class Supervisor:
    def __init__(self, workers: dict[str, object], max_calls: int = 3):
        if type(max_calls) is not int or max_calls < 1:
            raise ValueError("max_calls must be a positive integer")
        self.workers = dict(workers)
        self.max_calls = max_calls
        self.calls = 0
        self.completed: dict[str, WorkerResult] = {}

    def dispatch(self, worker_name: str, task: TaskEnvelope) -> WorkerResult:
        task.validate()
        if task.task_id in self.completed:
            cached = self.completed[task.task_id]
            cached.validate_for(task)
            return cached
        if worker_name not in self.workers:
            raise PermissionError("worker is not allowlisted")
        if self.calls >= self.max_calls:
            raise RuntimeError("supervisor call budget exhausted")
        worker = self.workers[worker_name]
        self.calls += 1
        result = worker.run(task)
        result.validate_for(task)
        self.completed[task.task_id] = result
        return result

    def execute_plan(self, plan: list[tuple[str, TaskEnvelope]]) -> dict:
        if not isinstance(plan, list) or len(plan) > self.max_calls:
            raise ValueError("plan exceeds configured call budget")
        results = []
        for worker_name, task in plan:
            results.append(self.dispatch(worker_name, task))
        return {"status": "done" if all(r.status == "ok" for r in results) else "partial",
                "results": results, "calls_used": self.calls}
