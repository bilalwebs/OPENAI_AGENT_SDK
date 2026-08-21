from agents import (
    Agent,
    GuardrailFunctionOutput,
    RunContextWrapper,
    Runner,
    TResponseInputItem,
    input_guardrail,
)

from my_agent.guardrails_agents import guardrail_agent


@input_guardrail
async def guardrails_input_function(
    ctx: RunContextWrapper[None],
    agent: Agent,
    input: str | list[TResponseInputItem],
) -> GuardrailFunctionOutput:

    print("\n<--- INPUT GUARDRAIL RUNNING --->")

    result = await Runner.run(
        guardrail_agent,
        input,
        context=ctx.context
    )

    print("Guardrail result:", result.final_output)

    return GuardrailFunctionOutput(
        output_info=result.final_output,

        # Hotel se related nahi hai → BLOCK
        tripwire_triggered=(
            not result.final_output.is_hotel_sannata_query
        ),
    )