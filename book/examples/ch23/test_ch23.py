import unittest
from ch23 import route, build

class ChapterTests(unittest.TestCase):
    def test_boundary(self):
        self.assertEqual(route({"pps": 1000}), "review")
    def test_low(self):
        self.assertEqual(route({"pps": 999}), "record")
    def test_invalid(self):
        for value in (-1, True, "1000", None):
            with self.subTest(value=value), self.assertRaises(ValueError):
                route({"pps": value})
    def test_checkpoint(self):
        try:
            import langgraph
        except ImportError:
            self.skipTest("langgraph not installed")
        app = build()
        config = {"configurable": {"thread_id": "test"}}
        app.invoke({"pps": 1200, "status": ""}, config)
        self.assertEqual(app.get_state(config).values["status"], "review")
