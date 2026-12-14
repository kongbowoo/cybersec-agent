import unittest
from contracts import TaskEnvelope, Evidence, WorkerResult

class ContractTests(unittest.TestCase):
    def test_valid_task(self):
        TaskEnvelope("t1", "c1", "192.0.2.1", "read_telemetry").validate()
    def test_invalid_target(self):
        with self.assertRaises(ValueError):
            TaskEnvelope("t1", "c1", "not-an-ip", "read_telemetry").validate()
    def test_forbidden_operation(self):
        with self.assertRaises(PermissionError):
            TaskEnvelope("t1", "c1", "192.0.2.1", "delete_firewall_rule").validate()
    def test_schema_version(self):
        with self.assertRaises(ValueError):
            TaskEnvelope("t1", "c1", "192.0.2.1", "read_telemetry", schema_version=2).validate()
    def test_result_correlation(self):
        task = TaskEnvelope("t1", "c1", "192.0.2.1", "read_telemetry")
        with self.assertRaises(ValueError):
            WorkerResult("t2", "c1", "traffic", "ok").validate_for(task)
    def test_evidence_requires_provenance(self):
        with self.assertRaises(ValueError):
            Evidence("", "source", "traffic", {}).validate()

if __name__ == "__main__":
    unittest.main()
