

# dynamic_instruction.py
from agents import RunContextWrapper
from data.data_schema import UserContext


def dyna_instruction(
    ctx: RunContextWrapper[UserContext],
    agent
):
    return f"""
    The user's name is {ctx.context.name}.
    The user's age is {ctx.context.age}.
    The user's role is {ctx.context.role}.

    You are a helpful assistant.
    Always respond clearly and politely.
    """
