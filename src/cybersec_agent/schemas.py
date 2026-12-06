from pydantic import BaseModel, Field, IPvAnyAddress


class AgentRequest(BaseModel):
    task: str = Field(min_length=3, max_length=4000)
    target_ip: IPvAnyAddress | None = None


class AgentResponse(BaseModel):
    result: str
    target_ip: str | None = None
    data_source: str = "simulated"
    safety_mode: str = "read-only"


class TrafficStats(BaseModel):
    target_ip: str
    bps: int = Field(ge=0)
    pps: int = Field(ge=0)
    tcp_syn_pps: int = Field(ge=0)
    udp_pps: int = Field(ge=0)


class DetectionResult(BaseModel):
    detected: bool
    attack_type: str
    syn_ratio: float
    evidence: list[str]
    limitations: list[str] = []
