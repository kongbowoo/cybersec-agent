import unittest
from contracts import TaskEnvelope
from workers import TrafficAgent, ThreatIntelligenceAgent, KnowledgeAgent

class WorkerTests(unittest.TestCase):
    def test_traffic_worker_returns_simulated_evidence(self):
        task = TaskEnvelope("t1", "c1", "192.0.2.1", "read_telemetry")
        result = TrafficAgent().run(task)
        self.assertEqual(result.status, "ok")
        self.assertEqual(result.evidence[0].data["pps"], 1200)
        self.assertEqual(result.evidence[0].source, "simulated-telemetry")
    def test_worker_denies_wrong_operation(self):
        task = TaskEnvelope("t1", "c1", "192.0.2.1", "lookup_intel")
        self.assertEqual(TrafficAgent().run(task).status, "denied")
    def test_intel_zero_is_valid_success(self):
        task = TaskEnvelope("t2", "c1", "192.0.2.1", "lookup_intel")
        result = ThreatIntelligenceAgent().run(task)
        self.assertEqual(result.status, "ok")
        self.assertEqual(result.evidence[0].data["matches"], 0)
    def test_knowledge_worker(self):
        task = TaskEnvelope("t3", "c1", "192.0.2.1", "retrieve_knowledge")
        self.assertEqual(KnowledgeAgent().run(task).evidence[0].kind, "knowledge")

if __name__ == "__main__":
    unittest.main()
