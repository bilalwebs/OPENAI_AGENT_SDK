
# hotel_tool.py
from agents import function_tool

from guardrails.tool_guardrail import (
    check_tool_input,
    check_tool_output,
)


@function_tool(
    tool_input_guardrails=[
        check_tool_input
    ],

    tool_output_guardrails=[
        check_tool_output
    ]
)
def get_room_availability(room_type: str) -> str:

    print("\n<--- HOTEL TOOL RUNNING --->")

    if room_type.lower() == "standard":
        return "Standard rooms: 50 available"

    elif room_type.lower() == "deluxe":
        return "Deluxe rooms: 30 available"

    return f"{room_type} rooms: 10 available"