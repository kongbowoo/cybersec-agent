"""End-to-end simulated CyberSec Agent graduation service."""
from hashlib import sha256
from security import Principal, ToolRequest, ToolGateway
from detectors import dns_rsl_features, ddos_features, pcap_csv_summary

def build_gateway():
    tools = {
        "traffic.read": lambda target: {"target": target, "pps": 1200, "baseline_pps": 100},
        "dns.read": lambda names, zone, whitelist=None: dns_rsl_features(names, zone, whitelist),
        "ddos.read": lambda target, pps, baseline_pps, cpu_percent, drop_pps=0:
            {"target": target, **ddos_features(pps, baseline_pps, cpu_percent, drop_pps)},
        "pcap.read": lambda rows: pcap_csv_summary(rows),
    }
    return ToolGateway(tools, {"192.0.2.10", "198.51.100.20"}, max_calls=10)

def run_demo():
    principal = Principal("analyst-demo", "tenant-lab",
                          frozenset({"traffic.read", "dns.read", "ddos.read", "pcap.read"}))
    gateway = build_gateway()
    traffic = gateway.invoke(principal, ToolRequest(
        "req-1", "tenant-lab", "traffic.read", {"target": "192.0.2.10"}))
    dns = gateway.invoke(principal, ToolRequest(
        "req-2", "tenant-lab", "dns.read",
        {"names": ["a.example.org", "b.example.org", "a.example.org",
                   "c.example.org", "www.example.org"],
         "zone": "example.org", "whitelist": {"www.example.org"}}))
    ddos = gateway.invoke(principal, ToolRequest(
        "req-3", "tenant-lab", "ddos.read",
        {"target": "192.0.2.10", "pps": 1200, "baseline_pps": 100, "cpu_percent": 91, "drop_pps": 50}))
    pcap = gateway.invoke(principal, ToolRequest(
        "req-4", "tenant-lab", "pcap.read",
        {"rows": [{"protocol": "TCP", "bytes": 60},
                  {"protocol": "UDP", "bytes": 80}]}))
    evidence = [
        {"id": "ev-traffic-1", "source": "simulated-telemetry", "data": traffic},
        {"id": "ev-dns-1", "source": "synthetic-dns-requests", "data": dns},
        {"id": "ev-ddos-1", "source": "simulated-device-counters", "data": ddos},
        {"id": "ev-pcap-1", "source": "synthetic-packet-summary", "data": pcap},
    ]
    for item in evidence:
        item["sha256"] = sha256(repr(item["data"]).encode()).hexdigest()
    return {"mode": "offline-simulation", "evidence": evidence,
            "recommendation": "analyst_review_only",
            "tool_calls": len(gateway.audit), "audit": gateway.audit,
            "safety": "No live network access, no production changes, synthetic records only."}

if __name__ == "__main__":
    import json
    print(json.dumps(run_demo(), ensure_ascii=False, indent=2))
