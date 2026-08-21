from agents import function_tool


@function_tool
async def plus(n1: int, n2: int) -> str:
    """
    This is plus function

    args:
        n1: int
        n2: int

    return:
        str
    """

    print("<----------- PLUS TOOL ------------->")

    return f"your answer is {n1} + {n2} = {n1 + n2}"


@function_tool
async def subtract(n1: int, n2: int) -> str:
    """
    This is subtract function

    args:
        n1: int
        n2: int

    return:
        str
    """

    print("<----------- SUBTRACT TOOL ------------->")

    return f"your answer is {n1} - {n2} = {n1 - n2}"

@function_tool
async def multiply(n1: int, n2: int) -> str:
    """
    This is multiply function

    args:
        n1: int
        n2: int

    return:
        str
    """

    print("<----------- MULTIPLY TOOL ------------->")

    return f"your answer is {n1} * {n2} = {n1 * n2}"