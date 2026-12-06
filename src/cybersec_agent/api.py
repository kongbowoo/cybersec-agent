from fastapi import FastAPI, HTTPException

from cybersec_agent.agent import run_agent
from cybersec_agent.schemas import AgentRequest, AgentResponse

app = FastAPI(
    title="CyberSec Agent API",
    version="0.1.0",
    description="Read-only network security analysis agent using simulated telemetry.",
)


@app.get("/health")
async def health():
    return {"status": "ok", "data_source": "simulated", "safety_mode": "read-only"}


@app.post("/agent/run", response_model=AgentResponse)
async def run(request: AgentRequest):
    try:
        target = str(request.target_ip) if request.target_ip else None
        task = request.task
        if target and target not in task:
            task = f"{task}\nTarget IP: {target}"
        result = await run_agent(task)
        return AgentResponse(result=result, target_ip=target)
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Agent execution failed: {type(exc).__name__}") from exc
