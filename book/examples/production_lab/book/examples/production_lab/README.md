# CyberSec Agent Graduation Lab (Chapters 36-50)

Python 3.11+, standard library only. This is an offline deterministic graduation exercise. It does not invoke a model, scan networks, query live intelligence, or change production policies.

## Run from repository root

```bash
python book/examples/production_lab/service.py
python -m unittest discover -s book/examples/production_lab -p "test_*.py" -v
```

## Components

- `security.py`: principal, tenant boundary, tool allowlist, target allowlist, call budget and audit.
- `detectors.py`: DNS random-subdomain request features, DDoS telemetry heuristics and bounded packet-summary aggregation.
- `service.py`: integrated simulated research run with four evidence records and SHA-256 evidence fingerprints.
- `test_*.py`: authorization, input boundaries, detector behavior and end-to-end integration tests.

## Chapters linked to the lab

- 36-40: Harness, recovery concepts, prompt-injection-resistant tool boundary, evaluation and budget governance.
- 41-45: security-agent architecture, PCAP summary, DNS RSL, DDoS assessment and threat evidence integration.
- 46-50: API/UI/containers/CI/CD and graduation acceptance design. The API and UI chapters include separate FastAPI examples; this lab keeps its executable core dependency-free for reliable CI.

## Safety and limits

The lab uses RFC 5737 documentation IP addresses and synthetic records. DNS features are request-side only; no DNS responses or NXDOMAIN rates are inferred. DDoS thresholds are heuristic examples. Evidence hashes are integrity fingerprints for the demo objects, not trusted timestamps or digital signatures. Production requires authenticated identities, durable audit, schema validation, isolation, secret management, real dataset validation and human approval for all enforcement actions.
