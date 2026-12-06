# CyberSec Agent

An extensible network-security analysis agent built with **LangGraph** and an OpenAI-compatible LLM endpoint. The first milestone uses simulated telemetry; adapters for real monitoring and security-device APIs can be added later.

> Safety by default: this starter project is read-only. It analyzes simulated traffic and produces recommendations, but it does not modify firewall, routing, or mitigation policies.

## Features

- LangGraph-based tool-calling agent with a bounded workflow
- OpenAI-compatible local model endpoint (Ollama, vLLM, LM Studio, or compatible gateway)
- Simulated DDoS telemetry and deterministic SYN-flood heuristic
- Pydantic schemas for structured inputs and outputs
- FastAPI endpoint and command-line entry point
- Unit tests and Docker Compose quick start

## Architecture

```text
User / CLI / REST API
        |
        v
  FastAPI / CLI
        |
        v
 LangGraph Security Agent <----> OpenAI-compatible LLM
        |
        +---- traffic telemetry tool (simulated)
        +---- deterministic detection tool
        +---- attack event lookup tool (simulated)
        |
        v
 Evidence-backed analysis and recommendations
```

The LLM coordinates tools and explains results. Numeric detection is performed by deterministic code, not by asking the model to infer attack status from prose.

## Requirements

- Python 3.11+
- An OpenAI-compatible chat-completions endpoint
- Optional: Docker and Docker Compose

## Quick start

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # Linux/macOS
   source .venv/bin/activate
   # Windows PowerShell
   # .venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```bash
   pip install -e ".[dev]"
   ```

3. Configure the model endpoint:

   ```bash
   cp .env.example .env
   ```

   Edit `.env`. Example for a local OpenAI-compatible server:

   ```dotenv
   LLM_BASE_URL=http://localhost:11434/v1
   LLM_API_KEY=local
   LLM_MODEL=qwen2.5:7b
   ```

   The model server must expose a chat-completions-compatible API and support tool calling. Model names and tool-calling support vary by server.

4. Run the CLI:

   ```bash
   cybersec-agent "分析 192.0.2.10 是否存在 DDoS 攻击"
   ```

5. Or start the API:

   ```bash
   uvicorn cybersec_agent.api:app --reload
   ```

   Then open `http://127.0.0.1:8000/docs`.

## API

`POST /agent/run`

Request:

```json
{
  "task": "分析 192.0.2.10 是否存在 DDoS 攻击",
  "target_ip": "192.0.2.10"
}
```

The API returns the agent's text result and execution metadata. The current data source is simulated.

## Configuration

| Variable | Default | Description |
|---|---|---|
| `LLM_BASE_URL` | `http://localhost:11434/v1` | OpenAI-compatible API base URL |
| `LLM_API_KEY` | `local` | API key; use a secret in real deployments |
| `LLM_MODEL` | `qwen2.5:7b` | Chat model name |
| `LLM_TEMPERATURE` | `0` | Sampling temperature |
| `AGENT_MAX_STEPS` | `8` | Maximum graph/tool steps |

## Project layout

```text
src/cybersec_agent/
  agent.py       LangGraph agent construction
  api.py         FastAPI service
  cli.py         CLI entry point
  config.py      Environment configuration
  detection.py   Deterministic detection logic
  schemas.py     Pydantic request/result schemas
  tools.py       Simulated security tools
tests/
  test_detection.py
  test_tools.py
```

## Development

```bash
pip install -e ".[dev]"
pytest
ruff check .
```

## Roadmap

- [x] V0.1: single-agent tool calling with simulated telemetry
- [x] Deterministic detection baseline and structured schemas
- [x] FastAPI and CLI entry points
- [ ] V0.2: real monitoring API adapter
- [ ] V0.3: security knowledge-base RAG
- [ ] V0.4: session history and persistent state
- [ ] V0.5: LangGraph planning, checkpoints, and human review
- [ ] V0.8: MCP server and specialist agents
- [ ] V1.0: deployment hardening, observability, evaluation suite

## Security notes

- Do not expose the API publicly without authentication and network controls.
- Treat all tool outputs and retrieved documents as untrusted data.
- Keep response/mitigation tools disabled until authorization, approval, audit, and rollback are implemented.
- Set hard limits for model calls, tool execution time, concurrency, and token budgets in production.
- Use sanitized telemetry in development and tests.

## License

MIT
