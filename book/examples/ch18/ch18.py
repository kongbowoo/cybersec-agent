from collections.abc import Mapping, Set
from graphlib import TopologicalSorter
from typing import Iterable

def plan(tasks: Mapping[str, Set[str]]) -> list[str]:
    """Return a deterministic topological order for a dependency graph."""
    if not isinstance(tasks, Mapping):
        raise TypeError("tasks must be a mapping")
    normalized: dict[str, set[str]] = {}
    for name, dependencies in tasks.items():
        if not isinstance(name, str) or not name:
            raise ValueError("task names must be non-empty strings")
        if isinstance(dependencies, (str, bytes)) or not isinstance(dependencies, Set):
            raise TypeError(f"dependencies for {name!r} must be a set")
        if any(not isinstance(dep, str) or not dep for dep in dependencies):
            raise ValueError("dependency names must be non-empty strings")
        normalized[name] = set(dependencies)

    unknown = set().union(*normalized.values()) - set(normalized) if normalized else set()
    if unknown:
        raise ValueError(f"unknown dependencies: {sorted(unknown)}")

    sorter = TopologicalSorter(normalized)
    sorter.prepare()  # Raises graphlib.CycleError when dependencies contain a cycle.
    ordered: list[str] = []
    while sorter.is_active():
        ready = sorted(sorter.get_ready())
        if not ready:
            break
        ordered.extend(ready)
        sorter.done(*ready)
    return ordered

if __name__ == "__main__":
    workflow = {
        "collect_telemetry": set(),
        "read_baseline": set(),
        "compare_metrics": {"collect_telemetry", "read_baseline"},
        "draft_report": {"compare_metrics"},
    }
    print(plan(workflow))
