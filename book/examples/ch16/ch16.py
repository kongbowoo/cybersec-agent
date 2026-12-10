from collections.abc import Callable
from copy import deepcopy
from typing import Any

Decision = Callable[[list[dict[str, Any]]], str]
Reader = Callable[[], dict[str, Any]]

def run(decide: Decision, read: Reader, max_steps: int = 3) -> dict[str, Any]:
    """Run a bounded read-only Agent loop with isolated evidence snapshots."""
    if not callable(decide) or not callable(read):
        raise TypeError("decide and read must be callable")
    if type(max_steps) is not int or max_steps <= 0:
        raise ValueError("max_steps must be a positive integer")

    evidence: list[dict[str, Any]] = []
    trace: list[dict[str, Any]] = []
    for step in range(1, max_steps + 1):
        action = decide(deepcopy(evidence))
        if not isinstance(action, str):
            raise TypeError("decision must be a string")
        if action == "finish":
            return {"status": "finished", "steps": step, "evidence": evidence, "trace": trace}
        if action != "read":
            raise ValueError(f"unsupported action: {action!r}")

        observation = read()
        if not isinstance(observation, dict):
            raise TypeError("reader must return a dictionary")
        snapshot = deepcopy(observation)
        evidence.append(snapshot)
        trace.append({"step": step, "action": "read", "evidence_index": len(evidence) - 1})

    return {"status": "budget_exhausted", "steps": max_steps,
            "evidence": evidence, "trace": trace}

if __name__ == "__main__":
    result = run(lambda items: "finish" if items else "read",
                 lambda: {"metric": "pps", "value": 1200, "source": "simulated"})
    print(result)
