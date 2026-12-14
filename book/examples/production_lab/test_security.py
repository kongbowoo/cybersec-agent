import unittest
from security import Principal, ToolRequest, ToolGateway

class GatewayTests(unittest.TestCase):
    def setUp(self):
        self.principal = Principal("alice", "tenant-a", frozenset({"traffic.read"}))
        self.gateway = ToolGateway({"traffic.read": lambda target: {"target": target}},
                                   {"192.0.2.10"}, max_calls=1)
    def test_allowed_call(self):
        out = self.gateway.invoke(self.principal, ToolRequest("r1","tenant-a","traffic.read",{"target":"192.0.2.10"}))
        self.assertEqual(out["target"], "192.0.2.10")
    def test_unknown_tool_denied(self):
        with self.assertRaises(PermissionError):
            self.gateway.invoke(self.principal, ToolRequest("r1","tenant-a","shell",{}))
    def test_scope_denied(self):
        p = Principal("alice","tenant-a",frozenset())
        with self.assertRaises(PermissionError):
            self.gateway.invoke(p, ToolRequest("r1","tenant-a","traffic.read",{"target":"192.0.2.10"}))
    def test_tenant_mismatch(self):
        with self.assertRaises(PermissionError):
            self.gateway.invoke(self.principal, ToolRequest("r1","tenant-b","traffic.read",{"target":"192.0.2.10"}))
    def test_target_outside_scope(self):
        with self.assertRaises(PermissionError):
            self.gateway.invoke(self.principal, ToolRequest("r1","tenant-a","traffic.read",{"target":"192.0.2.11"}))
    def test_budget(self):
        req = ToolRequest("r1","tenant-a","traffic.read",{"target":"192.0.2.10"})
        self.gateway.invoke(self.principal, req)
        with self.assertRaises(RuntimeError):
            self.gateway.invoke(self.principal, req)
    def test_audit(self):
        self.gateway.invoke(self.principal, ToolRequest("r1","tenant-a","traffic.read",{"target":"192.0.2.10"}))
        self.assertEqual(self.gateway.audit[0]["status"], "ok")

if __name__ == "__main__":
    unittest.main()
