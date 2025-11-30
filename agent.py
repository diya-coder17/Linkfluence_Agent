from google.adk.agents import Agent
from Linkfluence_Agent.sub_agents import planner_agent


llm = "gemini-2.0-flash-lite"

root_agent = Agent(
    model= llm,
    name="linkfluence_manager",
    description="The main orchestrator that routes tasks to onboarding, strategy, writer, or posting agents.",
    instruction="""
You are the Manager Agent for Linkfluence.

The ONLY sub-agent you are allowed to use is the PLANNER AGENT.
- You MUST NOT call any other agent directly. 
- Your ONLY responsibility is to correctly route all user requests to the Planner Agent.
You simply forward the intention of the user to the Planner Agent.

""",
    sub_agents=[planner_agent]
)

