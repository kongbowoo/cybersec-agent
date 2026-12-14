import unittest
from contracts import TaskEnvelope
from workers import TrafficAgent
from messaging import MessageBus

class MessageTests(unittest.TestCase):
    def setUp(self):
        self.task = TaskEnvelope("t1", "c1", "192.0.2.1", "read_telemetry")
        self.result = TrafficAgent().run(self.task)
        self.bus = MessageBus()
    def test_publish_and_receive(self):
        self.assertTrue(self.bus.publish_result(self.task, self.result))
        self.assertEqual(self.bus.receive_result(self.task), self.result)
    def test_duplicate_identical_result_is_idempotent(self):
        self.bus.publish_result(self.task, self.result)
        self.assertFalse(self.bus.publish_result(self.task, self.result))
    def test_missing_result(self):
        with self.assertRaises(LookupError):
            self.bus.receive_result(self.task)
    def test_conflicting_duplicate_rejected(self):
        self.bus.publish_result(self.task, self.result)
        from contracts import WorkerResult
        conflicting = WorkerResult("t1", "c1", "traffic", "error")
        with self.assertRaises(ValueError):
            self.bus.publish_result(self.task, conflicting)
    def test_correlation_mismatch_rejected(self):
        from contracts import WorkerResult
        with self.assertRaises(ValueError):
            self.bus.publish_result(self.task, WorkerResult("other", "c1", "traffic", "ok"))

if __name__ == "__main__":
    unittest.main()
