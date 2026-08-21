

# agents_tools.py

from agents import Agent
from my_config.groq_config import GROQ_MODEL

english_agent = Agent(
    name="English Agent",
    instructions="""
    You are an English translation specialist.
    Translate the user's message into English.
    """,
    model=GROQ_MODEL,
)


urdu_agent = Agent(
    name="Urdu Agent",
    instructions="""
    You are an Urdu translation specialist.
    Translate the user's message into Urdu.
    """,
    model=GROQ_MODEL,
)


orchestrator_agent = Agent(
    name="Orchestrator Agent",
    instructions="""
You are a translation manager.

    You have two specialized agents:
    - English translator
    - Urdu translator

    Use the appropriate agent according to the user's request.

    If the user asks for English translation,
    use the English translator.

    If the user asks for Urdu translation,
    use the Urdu translator.


""",
    model=GROQ_MODEL,
    tools=[
        english_agent.as_tool(
            tool_name="translate_to_english",
            tool_description="Translate the user's message into English."
        ),
        urdu_agent.as_tool(
            tool_name="translate_to_urdu",
            tool_description="Translate the user's message into Urdu."
        )
    ]
)
