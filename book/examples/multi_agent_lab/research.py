"""End-to-end offline multi-agent research workflow."""
import asyncio
from contracts import TaskEnvelope
from workers import TrafficAgent, ThreatIntelligenceAgent, KnowledgeAgent
from supervisor import Supervisor
from parallel import run_bounded
from analyst import analyze

async def run_research(target: str = "192.0.2.10") -> dict:
    traffic_task = TaskEnvelope("task-traffic", "research-001", target, "read_telemetry")
    intel_task = TaskEnvelope("task-intel", "research-001", target, "lookup_intel")
    knowledge_task = TaskEnvelope("task-knowledge", "research-001", target, "retrieve_knowledge")
    for task in (traffic_task, intel_task, knowledge_task):
        task.validate()

    supervisor = Supervisor({
        "traffic": TrafficAgent(),
        "threat_intelligence": ThreatIntelligenceAgent(),
        "knowledge": KnowledgeAgent(),
    }, max_calls=3)

    async def invoke(worker_name, task):
        await asyncio.sleep(0)
        return {"result": supervisor.dispatch(worker_name, task)}

    parallel = await run_bounded({
        "traffic": lambda: invoke("traffic", traffic_task),
        "threat_intelligence": lambda: invoke("threat_intelligence", intel_task),
        "knowledge": lambda: invoke("knowledge", knowledge_task),
    }, timeout_seconds=1, max_concurrency=3)

    results = [item["data"]["result"] for item in parallel.values()
               if item["status"] == "ok"]
    evidence = [item for result in results if result.status == "ok"
                for item in result.evidence]
    report = analyze(evidence)
    return {"mode": "offline_simulation", "target": target,
            "worker_status": {name: item["status"] for name, item in parallel.items()},
            "supervisor_calls": supervisor.calls,
            "report": report,
            "evidence": [{"id": item.evidence_id, "source": item.source,
                          "kind": item.kind, "data": item.data} for item in evidence],
            "safety": "Read-only simulated data; no real threat feed, LLM, or enforcement action."}

if __name__ == "__main__":
    import json
    print(json.dumps(asyncio.run(run_research()), ensure_ascii=False, indent=2))
