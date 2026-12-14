"""End-to-end offline multi-agent research workflow."""
import asyncio
from contracts import TaskEnvelope
from workers import TrafficAgent, ThreatIntelligenceAgent, KnowledgeAgent
from parallel import run_bounded
from analyst import analyze

async def run_research(target: str = "192.0.2.10") -> dict:
    traffic_task = TaskEnvelope("task-traffic", "research-001", target, "read_telemetry")
    intel_task = TaskEnvelope("task-intel", "research-001", target, "lookup_intel")
    knowledge_task = TaskEnvelope("task-knowledge", "research-001", target, "retrieve_knowledge")
    traffic_agent, intel_agent, knowledge_agent = (
        TrafficAgent(), ThreatIntelligenceAgent(), KnowledgeAgent())

    async def traffic_job():
        await asyncio.sleep(0)
        return traffic_agent.run(traffic_task).__dict__

    async def intel_job():
        await asyncio.sleep(0)
        return intel_agent.run(intel_task).__dict__

    async def knowledge_job():
        await asyncio.sleep(0)
        return knowledge_agent.run(knowledge_task).__dict__

    parallel = await run_bounded({
        "traffic": traffic_job, "threat_intelligence": intel_job,
        "knowledge": knowledge_job}, timeout_seconds=1, max_concurrency=3)

    results = [traffic_agent.run(traffic_task), intel_agent.run(intel_task),
               knowledge_agent.run(knowledge_task)]
    evidence = [item for result in results if result.status == "ok"
                for item in result.evidence]
    report = analyze(evidence)
    return {"mode": "offline_simulation", "target": target,
            "worker_status": {name: item["status"] for name, item in parallel.items()},
            "report": report,
            "evidence": [{"id": item.evidence_id, "source": item.source,
                          "kind": item.kind, "data": item.data} for item in evidence],
            "safety": "Read-only simulated data; no real threat feed, LLM, or enforcement action."}

if __name__ == "__main__":
    import json
    print(json.dumps(asyncio.run(run_research()), ensure_ascii=False, indent=2))
