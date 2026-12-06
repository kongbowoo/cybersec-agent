from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

from cybersec_agent.config import settings
from cybersec_agent.tools import TOOLS


SYSTEM_PROMPT = """You are CyberSec Agent, a cautious network-security analysis assistant.
Use tools to retrieve telemetry and deterministic detection results before making claims.
Clearly distinguish observed evidence, tool-derived conclusions, and hypotheses.
All data in this starter project is simulated. Never describe it as live production telemetry.
You are read-only: do not claim to block traffic or change security policies.
When evidence is insufficient, say so and request the missing telemetry.
Provide concise findings, evidence, uncertainty, and safe recommendations."""


def build_agent():
    model = ChatOpenAI(
        model=settings.llm_model,
        base_url=settings.llm_base_url,
        api_key=settings.llm_api_key,
        temperature=settings.llm_temperature,
        timeout=60,
        max_retries=2,
    )
    return create_react_agent(model, TOOLS, prompt=SYSTEM_PROMPT)


async def run_agent(task: str) -> str:
    agent = build_agent()
    result = await agent.ainvoke(
        {"messages": [{"role": "user", "content": task}]},
        config={"recursion_limit": settings.agent_max_steps * 2},
    )
    messages = result.get("messages", [])
    for message in reversed(messages):
        if getattr(message, "type", "") == "ai" and getattr(message, "content", None):
            if not getattr(message, "tool_calls", None):
                return str(message.content)
    return "Agent completed without a final text response."
