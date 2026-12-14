"""Deterministic, read-only workers. All records are simulated teaching data."""
from contracts import Evidence, TaskEnvelope, WorkerResult

class TrafficAgent:
    name = "traffic"

    def run(self, task: TaskEnvelope) -> WorkerResult:
        task.validate()
        if task.operation != "read_telemetry":
            return WorkerResult(task.task_id, task.correlation_id, self.name, "denied",
                                error="operation mismatch")
        evidence = Evidence("traffic-001", "simulated-telemetry", "traffic",
                            {"target": task.target, "pps": 1200, "baseline_pps": 100})
        return WorkerResult(task.task_id, task.correlation_id, self.name, "ok", (evidence,))

class ThreatIntelligenceAgent:
    name = "threat_intelligence"

    def run(self, task: TaskEnvelope) -> WorkerResult:
        task.validate()
        if task.operation != "lookup_intel":
            return WorkerResult(task.task_id, task.correlation_id, self.name, "denied",
                                error="operation mismatch")
        evidence = Evidence("intel-001", "simulated-intel-feed", "threat_intel",
                            {"target": task.target, "matches": 0, "feed_status": "available"})
        return WorkerResult(task.task_id, task.correlation_id, self.name, "ok", (evidence,))

class KnowledgeAgent:
    name = "knowledge"

    def run(self, task: TaskEnvelope) -> WorkerResult:
        task.validate()
        if task.operation != "retrieve_knowledge":
            return WorkerResult(task.task_id, task.correlation_id, self.name, "denied",
                                error="operation mismatch")
        evidence = Evidence("knowledge-001", "curated-teaching-note", "knowledge",
                            {"statement": "Traffic anomalies require comparison with a valid service baseline.",
                             "version": "demo-1"})
        return WorkerResult(task.task_id, task.correlation_id, self.name, "ok", (evidence,))
