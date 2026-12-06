from cybersec_agent.detection import detect_syn_flood
from cybersec_agent.schemas import TrafficStats


def test_detects_high_syn_ratio():
    stats = TrafficStats(
        target_ip="192.0.2.10",
        bps=8_000_000_000,
        pps=1_200_000,
        tcp_syn_pps=850_000,
        udp_pps=200_000,
    )
    result = detect_syn_flood(stats)
    assert result.detected is True
    assert result.attack_type == "SYN_FLOOD"
    assert result.syn_ratio > 0.5


def test_does_not_flag_low_syn_ratio():
    stats = TrafficStats(
        target_ip="192.0.2.20",
        bps=100_000_000,
        pps=100_000,
        tcp_syn_pps=1_000,
        udp_pps=10_000,
    )
    result = detect_syn_flood(stats)
    assert result.detected is False


def test_zero_pps_is_handled():
    stats = TrafficStats(
        target_ip="192.0.2.30",
        bps=0,
        pps=0,
        tcp_syn_pps=0,
        udp_pps=0,
    )
    result = detect_syn_flood(stats)
    assert result.detected is False
