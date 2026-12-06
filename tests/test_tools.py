from cybersec_agent.tools import get_recent_attack_events


def test_simulated_event_lookup():
    events = get_recent_attack_events.invoke({"target_ip": "192.0.2.10"})
    assert len(events) == 1
    assert events[0]["source_kind"] == "simulated"


def test_unknown_target_has_no_events():
    events = get_recent_attack_events.invoke({"target_ip": "192.0.2.99"})
    assert events == []
