from langchain_core.tools import tool

from cybersec_agent.detection import detect_syn_flood
from cybersec_agent.schemas import TrafficStats


# Reserved documentation/test address. Replace this fixture with a monitoring API adapter.
SIMULATED_TARGET = "192.0.2.10"


@tool
def get_traffic_stats(target_ip: str) -> dict:
    """Get recent traffic counters for a target IP. Data is simulated in this starter version."""
    stats = TrafficStats(
        target_ip=target_ip,
        bps=8_000_000_000,
        pps=1_200_000,
        tcp_syn_pps=850_000,
        udp_pps=200_000,
    )
    return stats.model_dump()


@tool
def detect_ddos_from_stats(target_ip: str) -> dict:
    """Run deterministic DDoS heuristic checks against simulated traffic counters."""
    stats = TrafficStats(
        target_ip=target_ip,
        bps=8_000_000_000,
        pps=1_200_000,
        tcp_syn_pps=850_000,
        udp_pps=200_000,
    )
    return detect_syn_flood(stats).model_dump()


@tool
def get_recent_attack_events(target_ip: str) -> list[dict]:
    """Look up recent simulated attack events for a target IP."""
    if target_ip != SIMULATED_TARGET:
        return []
    return [
        {
            "event_id": "sim-event-001",
            "target_ip": target_ip,
            "attack_type": "SYN_FLOOD",
            "source": "198.51.100.10",
            "observed_pps": 300_000,
            "source_kind": "simulated",
        }
    ]


TOOLS = [get_traffic_stats, detect_ddos_from_stats, get_recent_attack_events]
