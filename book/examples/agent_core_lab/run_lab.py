"""Integrated, simulated read-only DDoS triage lab for chapters 16-20."""
from pathlib import Path
import sys

EXAMPLES_ROOT = Path(__file__).resolve().parents[1]
if str(EXAMPLES_ROOT) not in sys.path:
    sys.path.insert(0, str(EXAMPLES_ROOT))

from ch16.ch16 import run
from ch17.ch17 import react
from ch18.ch18 import plan
from ch19.ch19 import demo
from ch20.ch20 import Task

TARGET = "192.0.2.10"  # TEST-NET-1 documentation address; no real host is contacted.

def main() -> dict:
    tools = demo()
    workflow = {
        "collect_telemetry": set(),
        "read_baseline": set(),
        "compare_metrics": {"collect_telemetry", "read_baseline"},
        "draft_report": {"compare_metrics"},
    }
    execution_order = plan(workflow)

    # Chapter 16 loop calls the chapter 19 registered read-only tool.
    agent_result = run(
        decide=lambda evidence: "finish" if evidence else "read",
        read=lambda: tools.execute(
            "read_telemetry", {"target": TARGET},
            {"traffic:read"}, {TARGET},
        ),
        max_steps=3,
    )
    if agent_result["status"] != "finished" or len(agent_result["evidence"]) != 1:
        raise RuntimeError("triage loop did not complete as expected")

    # Chapter 17 uses the observation to make a bounded, deterministic assessment.
    current_pps = agent_result["evidence"][0]["pps"]
    assessment = react(lambda: current_pps, lambda: 100, threshold=10)

    # Chapter 20 records a version-bound approval of a simulated recommendation.
    proposal = (
        f"Review target {TARGET}: assessment={assessment['status']}, "
        f"ratio={assessment.get('ratio', 'n/a')}. No mitigation is executed."
    )
    task = Task(proposal, task_id="simulated-ddos-triage-001")
    approval_digest = task.digest()
    approval_version = task.version
    task.approve(approval_digest, approval_version, authorized=True)  # simulated reviewer only

    return {
        "mode": "simulation_only",
        "execution_order": execution_order,
        "agent_loop": agent_result,
        "assessment": assessment,
        "approval": {
            "state": task.state,
            "task_id": task.task_id,
            "version": task.version,
            "proposal": task.proposal,
            "digest": task.digest(),
            "note": "Simulated approval; no production policy or device was changed.",
        },
    }

if __name__ == "__main__":
    import json
    print(json.dumps(main(), ensure_ascii=False, indent=2))
