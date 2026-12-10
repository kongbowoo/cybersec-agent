import os

def telemetry(target: str) -> dict:
    """Read simulated PPS for the authorized documentation address."""
    if target != "192.0.2.1":
        raise PermissionError("target denied")
    return {"target": target, "pps": 1200, "source": "simulated"}

def live():
    for key in ("OPENAI_API_KEY", "OPENAI_MODEL"):
        if not os.getenv(key):
            raise RuntimeError(f"Missing {key}")
    from agents import Agent, Runner, function_tool
    agent = Agent(name="Traffic analyst",
                  instructions="Use authorized simulated telemetry only. Report evidence and limitations.",
                  model=os.environ["OPENAI_MODEL"], tools=[function_tool(telemetry)])
    return Runner.run_sync(agent, "Review 192.0.2.1", max_turns=3).final_output

if __name__ == "__main__":
    print(telemetry("192.0.2.1"))
