# Multi-Agent CyberSec Research Lab (Chapters 31-35)

Python 3.11+; standard library only. This lab is deterministic and offline: it uses simulated telemetry, a fabricated threat-intelligence response and a curated teaching note. It does not call an LLM, query a live threat feed, scan a network, or change a firewall.

## Run

From the repository root:

```bash
python book/examples/multi_agent_lab/research.py
python -m unittest discover -s book/examples/multi_agent_lab -p "test_*.py" -v
```

## Architecture

- `contracts.py`: versioned task, evidence and result contracts.
- `workers.py`: Traffic, Threat Intelligence and Knowledge worker agents.
- `supervisor.py`: allowlisted routing, bounded calls and idempotent task IDs.
- `messaging.py`: in-memory message delivery and correlation checks.
- `parallel.py`: bounded asynchronous fan-out, timeout and structured failures.
- `analyst.py`: evidence-only deterministic analysis; never confirms an attack from a single threshold.
- `research.py`: end-to-end orchestrator and report.

The lab uses fixed demonstration evidence. A task ID is a correlation/idempotency key, not authentication. Production systems must authenticate the caller and worker, authorize each operation server-side, validate tenant context and schema, enforce deadlines and budgets, and audit all messages. A model-generated plan is untrusted input and must pass the Supervisor allowlist.

## Test inventory

- Contracts and schema boundaries: 6
- Worker roles and operation scope: 4
- Supervisor routing and budgets: 5
- Message correlation/idempotency: 5
- Async timeouts and errors: 5
- Evidence analyst: 5
- End-to-end research: 4

Total: 34 unit/integration tests.
