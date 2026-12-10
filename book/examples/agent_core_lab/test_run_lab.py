import unittest
from run_lab import main

class IntegratedLabTests(unittest.TestCase):
    def test_end_to_end_simulated_triage(self):
        result = main()
        self.assertEqual(result["mode"], "simulation_only")
        self.assertEqual(result["agent_loop"]["status"], "finished")
        self.assertEqual(result["assessment"]["status"], "review")
        self.assertEqual(result["approval"]["state"], "approved")

    def test_plan_respects_dependencies(self):
        order = main()["execution_order"]
        self.assertLess(order.index("collect_telemetry"), order.index("compare_metrics"))
        self.assertLess(order.index("read_baseline"), order.index("compare_metrics"))
        self.assertLess(order.index("compare_metrics"), order.index("draft_report"))

    def test_result_explicitly_says_no_mitigation(self):
        result = main()
        self.assertIn("No mitigation is executed", result["approval"]["proposal"])
