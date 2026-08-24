from agents import Agent, ModelSettings

# from agents.agent import StopAtTools

# from my_config.groq_config import GROQ_MODEL
from my_config.gemini_config import GEMINI_MODEL
from tools.math_tool import plus
# from tools.math_tool import plus, subtract, multiply

# from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX

# gemini_agents = Agent(
#     name="Gemini Math Assistant",

#     instructions="""
#     You are a math assistant.
#     """,

#     model=GROQ_MODEL,

#     tools=[
#         plus,
#         subtract,
#         multiply
#     ],
#     # tool_use_behavior="stop_on_first_tool" # stop the first stop tool, and return the output of the tool as the final answer
#     # tool_use_behavior="run_llm_again" # run the llm again after using the tool, and return the final answer from the llm
#     tool_use_behavior=StopAtTools(stop_at_tool_names=["plus", "multiply"]),
#     # model_settings=ModelSettings(tool_choice="none")
#     # model_settings=ModelSettings(tool_choice="auto")
#     # model_settings=ModelSettings(tool_choice="required")
#     model_settings=ModelSettings(tool_choice="multiply",parallel_tool_calls=True),
#     # reset_tool_choice=False
#     # reset_tool_choice=True
# )


# handoff

# gemini_agents = Agent(
#     name="Gemini Math Assistant",
#     instructions="""
#     You are a math assistant.
#     """,
#     model=GROQ_MODEL,
#     tools=[
#         plus,
#         subtract,
#         multiply
#     ],
# )


# math_agent = Agent(
#     name="Math Assistant",
#     instructions=f""" {RECOMMENDED_PROMPT_PREFIX}
#     You are helpfull math assistant.
#     """,
#     handoff_description=f"""this is a math teacher""",
#     model=GEMINI_MODEL,
#     tools=[
#         plus
#     ],
# )

# english_agent = Agent(
#     name="English Assistant",
#     instructions=f"""{RECOMMENDED_PROMPT_PREFIX}
#     You are helpfull english assistant.
#     """,
#     handoff_description="this is a english teacher",
#     model=GEMINI_MODEL,
#     tools=[
#         plus
#     ],
# )
# assistant = Agent(
#     name="Assistant",
#     instructions="""
#     You are helpfull assistant.
#     """,
#     model=GEMINI_MODEL,
#     handoffs=[english_agent, math_agent]
# )

# print(assistant.handoffs)


# # ! context
# from tools.ctx_age import get_age
# from instruction.dynamic_instruction import dyna_instruction
# from data.data_schema import UserContext

# assistant = Agent[UserContext](
#     name="Assistant",
#     instructions=dyna_instruction,
#     model=GEMINI_MODEL,
#     tools=[get_age]
# )


# ! session
# assistant = Agent(
#     name="Assistant",
#     instructions="you are helpfull assistant.",
#     model=GEMINI_MODEL,
# )

# runner
math_assistant = Agent(
    name="Math Assistant",
    instructions="You are a helpful math assistant.",
    model=GEMINI_MODEL,
    handoff_description="This is the math teacher.",
    tools=[plus]
)

assistant = Agent(
    name="Main Assistant",
    instructions="You are a helpful general assistant.",
    model=GEMINI_MODEL,
    handoffs=[math_assistant]
)