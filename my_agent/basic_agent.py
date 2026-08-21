

# basic_agent.py

from agents import Agent
from my_config.gemini_config import GEMINI_MODEL

teacher_agent = Agent(
    name="Teacher Agent",
    instructions="""
    You are a helpful programming teacher.
    Explain concepts in simple language.
    Give a small example when useful.
    """,
    model=GEMINI_MODEL,
)