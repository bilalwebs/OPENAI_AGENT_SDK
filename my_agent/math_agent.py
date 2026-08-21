from agents import Agent

from my_config.groq_config import GROQ_MODEL
from data.data_schema import MathResult
from tools.math_tool import (
    plus,
    subtract
)


math_agent = Agent(
    name="Math Agent",
    instructions="""
    You are a math teacher.

    Solve the user's mathematical problem using
    the available tools.

    Return the final answer according to the
    required output schema.

    For example, if the user asks:
    25 + 35

    return:
    n1 = 25
    n2 = 35
    operation = addition
    result = 60
    """,
    model=GROQ_MODEL,
    tools=[
        plus,
        subtract
    ],
    output_type=MathResult
)
