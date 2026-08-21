
# my_agents.py

from agents import Agent
from guardrails.guardrails_input_function import guardrails_input_function
from guardrails.guardrails_output_function import guardrails_output_function

from my_config.gemini_config import GEMINI_MODEL
from tools.hotel_tool import get_room_availability


hotel_assistant = Agent(
    name="Hotel Customer Care Assistant",

    instructions="""
    You are Hotel Sannata's Customer Care Assistant.

    Hotel Sannata has 200 total rooms.

    20 rooms are reserved for special guests.

    Use the get_room_availability tool
    when the user asks about room availability.
    """,

    model=GEMINI_MODEL,

    tools=[
        get_room_availability
    ],

    input_guardrails=[guardrails_input_function],
    output_guardrails=[guardrails_output_function],
)