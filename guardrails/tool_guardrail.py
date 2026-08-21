

# tool_guardrail.py
from agents import (
    ToolGuardrailFunctionOutput,
    tool_input_guardrail,
    tool_output_guardrail,
)


@tool_input_guardrail
def check_tool_input(data):

    print("\n<--- TOOL INPUT GUARDRAIL RUNNING --->")

    arguments = data.context.tool_arguments

    print("Tool arguments:", arguments)

    if "bank" in arguments.lower() or "account" in arguments.lower():

        return ToolGuardrailFunctionOutput.reject_content(
            "Bank or account information is not allowed."
        )

    return ToolGuardrailFunctionOutput.allow()


@tool_output_guardrail
def check_tool_output(data):

    print("\n<--- TOOL OUTPUT GUARDRAIL RUNNING --->")

    output = str(data.output)

    print("Tool output:", output)

    if "bank" in output.lower() or "account" in output.lower():

        return ToolGuardrailFunctionOutput.reject_content(
            "Tool output contains restricted account information."
        )

    return ToolGuardrailFunctionOutput.allow()