import os
from copy import deepcopy

def combine(traffic: dict, intel: dict) -> dict:
    if not isinstance(traffic, dict) or not isinstance(intel, dict):
        raise TypeError("evidence must be dictionaries")
    return {"evidence": deepcopy([traffic, intel]),
            "status": "review" if traffic and intel else "insufficient_evidence"}

def crew_demo():
    from crewai import Agent, Task, Crew, Process
    model = os.environ["CREW_MODEL"]
    analyst = Agent(role="Traffic analyst", goal="Summarize simulated PPS",
                    backstory="Read-only analyst", llm=model)
    reviewer = Agent(role="Evidence reviewer", goal="Check limitations",
                     backstory="Independent reviewer", llm=model)
    first = Task(description="Summarize simulated PPS 1200.", expected_output="Evidence", agent=analyst)
    second = Task(description="Review evidence; do not claim an attack.",
                  expected_output="Evidence and limitations", agent=reviewer, context=[first])
    return Crew(agents=[analyst, reviewer], tasks=[first, second],
                process=Process.sequential).kickoff()

async def autogen_demo():
    from autogen_agentchat.agents import AssistantAgent
    from autogen_agentchat.teams import RoundRobinGroupChat
    from autogen_ext.models.openai import OpenAIChatCompletionClient
    client = OpenAIChatCompletionClient(model=os.environ["OPENAI_MODEL"])
    try:
        analyst = AssistantAgent("analyst", model_client=client, system_message="Summarize simulated evidence.")
        reviewer = AssistantAgent("reviewer", model_client=client, system_message="Check limitations; do not claim an attack.")
        team = RoundRobinGroupChat([analyst, reviewer], max_turns=2)
        return await team.run(task="Review simulated PPS 1200.")
    finally:
        await client.close()

if __name__ == "__main__":
    print(combine({"pps": 1200}, {"source": "simulated"}))
