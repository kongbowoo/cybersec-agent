import unittest
from contracts import TaskEnvelope
from workers import TrafficAgent
from supervisor import Supervisor

class SupervisorTests(unittest.TestCase):
    def setUp(self):
        self.task = TaskEnvelope("t1", "c1", "192.0.2.1", "read_telemetry")
        self.supervisor = Supervisor({"traffic": TrafficAgent()}, max_calls=1)
    def test_dispatch(self):
        self.assertEqual(self.supervisor.dispatch("traffic", self.task).status, "ok")
    def test_unknown_worker_denied(self):
        with self.assertRaises(PermissionError):
            self.supervisor.dispatch("shell", self.task)
    def test_call_budget(self):
        self.supervisor.dispatch("traffic", self.task)
        second = TaskEnvelope("t2", "c2", "192.0.2.1", "read_telemetry")
        with self.assertRaises(RuntimeError):
            self.supervisor.dispatch("traffic", second)
    def test_duplicate_task_is_idempotent(self):
        first = self.supervisor.dispatch("traffic", self.task)
        second = self.supervisor.dispatch("traffic", self.task)
        self.assertEqual(first, second)
        self.assertEqual(self.supervisor.calls, 1)
    def test_plan_length_bounded(self):
        with self.assertRaises(ValueError):
            self.supervisor.execute_plan([("traffic", self.task), ("traffic", self.task)])

if __name__ == "__main__":
    unittest.main()
