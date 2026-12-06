from cybersec_agent.schemas import DetectionResult, TrafficStats


def detect_syn_flood(
    stats: TrafficStats,
    min_syn_pps: int = 500_000,
    min_syn_ratio: float = 0.50,
) -> DetectionResult:
    """A deliberately simple teaching heuristic; not production detection logic."""
    if stats.pps <= 0:
        return DetectionResult(
            detected=False,
            attack_type="UNKNOWN",
            syn_ratio=0.0,
            evidence=["No packets observed in the sample window."],
            limitations=["A zero counter does not establish that the target is healthy."],
        )

    ratio = stats.tcp_syn_pps / stats.pps
    detected = stats.tcp_syn_pps >= min_syn_pps and ratio >= min_syn_ratio

    return DetectionResult(
        detected=detected,
        attack_type="SYN_FLOOD" if detected else "NO_MATCH",
        syn_ratio=round(ratio, 4),
        evidence=[
            f"SYN packets per second: {stats.tcp_syn_pps}",
            f"Total packets per second: {stats.pps}",
            f"SYN share: {ratio:.2%}",
        ],
        limitations=[
            "Fixed thresholds are illustrative and must be calibrated against service baselines.",
            "Packet counters alone cannot confirm connection completion or attacker intent.",
            "Use multiple windows, historical baselines, and connection-state telemetry in production.",
        ],
    )
