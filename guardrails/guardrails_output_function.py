from agents import (
    GuardrailFunctionOutput,
    RunContextWrapper,
    Runner,
    output_guardrail,
)

from my_agent.guardrails_agents import guardrail_agent


@output_guardrail
async def guardrails_output_function(
    ctx: RunContextWrapper,
    agent,
    output
) -> GuardrailFunctionOutput:

    print("\n<--- OUTPUT GUARDRAIL RUNNING --->")

    result = await Runner.run(
        guardrail_agent,
        str(output),
        context=ctx.context
    )

    print("Output Guardrail result:", result.final_output)

    return GuardrailFunctionOutput(
        output_info=result.final_output,

        # Account / tax information detected
        # → BLOCK OUTPUT
        tripwire_triggered=(
            result.final_output.is_hotel_sannata_account_or_tax
        ),
    )