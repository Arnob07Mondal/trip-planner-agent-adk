from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    name="test",
    model="gemini-2.5-flash",
    instruction="You are the root agent that coordinates other agents.",
    sub_agents=[],
    tools=[],
)