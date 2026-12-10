# Agent Core Integrated Lab (Chapters 16-20)

A single simulated, read-only DDoS triage workflow that connects the five chapter exercises.

## Run

Python 3.11+; standard library only.

```bash
cd book/examples/agent_core_lab
python run_lab.py
python -m unittest -v test_run_lab
```

## How the five chapters connect

1. **Chapter 16 — Agent Loop:** runs a bounded decide/read/finish cycle.
2. **Chapter 17 — ReAct:** compares the observed PPS with a simulated baseline and returns review/unknown/no-threshold-hit.
3. **Chapter 18 — Planning:** generates a deterministic DAG execution order for telemetry, baseline, comparison and report tasks.
4. **Chapter 19 — Tools:** authorizes the registered read-only telemetry tool using a scope and target allowlist.
5. **Chapter 20 — Human approval:** binds a simulated approval to a proposal digest and version.

The integrated demo uses a documentation-only TEST-NET IP and fabricated telemetry. It does not connect to a real host, call a model API, change firewall/DDoS policies, or perform mitigation. The authorized=True value represents a simulated trusted reviewer result only; it is not production authentication.

The five chapter examples remain independently runnable. This directory demonstrates how their contracts fit together.
