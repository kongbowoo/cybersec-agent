import os

def combine(traffic: dict, intel: dict) -> dict:
    return {"evidence":[traffic,intel],"status":"review"}

def crew_demo():
    from crewai import Agent, Task, Crew
    analyst = Agent(role="Traffic analyst",goal="Summarize simulated evidence",
                    backstory="Read-only security analyst",llm=os.environ["CREW_MODEL"])
    task = Task(description="Summarize simulated PPS 1200; do not claim an attack.",
                expected_output="Evidence and limitations",agent=analyst)
    return Crew(agents=[analyst],tasks=[task]).kickoff()

async def autogen_demo():
    from autogen_agentchat.agents import AssistantAgent
    from autogen_ext.models.openai import OpenAIChatCompletionClient
    client = OpenAIChatCompletionClient(model=os.environ["OPENAI_MODEL"])
    try:
        agent = AssistantAgent("analyst",model_client=client)
        return await agent.run(task="Summarize simulated PPS 1200; do not claim an attack.")
    finally:
        await client.close()

if __name__ == "__main__":
    print(combine({"pps":1200},{"source":"simulated"}))
