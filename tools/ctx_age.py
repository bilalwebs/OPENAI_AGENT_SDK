
# ctx_age.py
from agents import function_tool, RunContextWrapper


@function_tool
async def get_age(ctx: RunContextWrapper):
    """age function"""

    print("<-- Age Tool --->")

    return f"{ctx.context['name']} is {ctx.context['age']} years old."