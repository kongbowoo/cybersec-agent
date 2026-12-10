import os

def telemetry(target: str) -> dict:
    if target != "192.0.2.1":
        raise PermissionError("target denied")
    return {"pps":1200,"source":"simulated"}

def live():
    from agents import Agent, Runner, function_tool
    tool = function_tool(telemetry)
    agent = Agent(name="Traffic analyst",instructions="Read only authorized simulated telemetry. Cite evidence.",
                  model=os.environ["OPENAI_MODEL"],tools=[tool])
    return Runner.run_sync(agent,"Review 192.0.2.1",max_turns=3).final_output

if __name__ == "__main__":
    print(telemetry("192.0.2.1"))
