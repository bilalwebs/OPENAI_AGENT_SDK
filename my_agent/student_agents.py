# from agents import Agent

# from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX

# from data.data_schema import MathResult
# from my_config.gemini_config import GEMINI_MODEL

# from tools.math_tool import (
#     plus,
#     subtract,
#     multiply
# )


# # =========================================================
# # Python Agent
# # =========================================================

# python_agent = Agent(
#     name="Python Agent",

#     instructions=f"""
#     {RECOMMENDED_PROMPT_PREFIX}

#     You are a Python specialist.

#     Answer questions related to:
#     - Python programming
#     - Python syntax
#     - lists
#     - dictionaries
#     - functions
#     - OOP
#     - errors
#     - Python projects

#     Explain concepts for beginners.
#     """,

#     model=GEMINI_MODEL,

#     handoff_description="""
#     Handles Python programming questions.
#     Use this agent when the user asks about Python.
#     """
# )


# # =========================================================
# # AI Agent
# # =========================================================

# ai_agent = Agent(
#     name="AI Agent",

#     instructions=f"""
#     {RECOMMENDED_PROMPT_PREFIX}

#     You are an AI specialist.

#     Answer questions related to:
#     - AI
#     - Generative AI
#     - LLMs
#     - LangChain
#     - AI Agents
#     - RAG
#     - Machine Learning

#     Explain concepts clearly for beginners.
#     """,

#     model=GEMINI_MODEL,

#     handoff_description="""
#     Handles AI, Generative AI, LLM,
#     LangChain, RAG and AI Agent questions.
#     """
# )


# # =========================================================
# # Career Agent
# # =========================================================

# career_agent = Agent(
#     name="Career Agent",

#     instructions=f"""
#     {RECOMMENDED_PROMPT_PREFIX}

#     You are a software engineering career advisor.

#     Help with:
#     - software engineering careers
#     - backend
#     - frontend
#     - AI engineering
#     - projects
#     - roadmaps
#     - interviews

#     Give practical and beginner-friendly advice.
#     """,

#     model=GEMINI_MODEL,

#     handoff_description="""
#     Handles software engineering career,
#     roadmap, project and interview questions.
#     """
# )


# # =========================================================
# # Math Agent
# # =========================================================

# math_agent = Agent(
#     name="Math Agent",

#     instructions=f"""
#     {RECOMMENDED_PROMPT_PREFIX}

#     You are a math specialist.

#     Solve mathematical problems.

#     You have three tools:

#     1. plus
#     2. subtract
#     3. multiply

#     ALWAYS use the appropriate tool for calculations.

#     Do not calculate the final numerical answer yourself
#     when a tool is available.

#     Return the result according to the required
#     output schema.

#     Explain the answer clearly.
#     """,

#     model=GEMINI_MODEL,

#     tools=[
#         plus,
#         subtract,
#         multiply
#     ],

#     handoff_description="""
#     Handles mathematical questions,
#     addition, subtraction and multiplication.
#     Use this agent when the user asks for calculations.
#     """,

#     output_type=MathResult
# )


# # =========================================================
# # Triage Agent
# # =========================================================

# triage_agent = Agent(
#     name="Student Triage Agent",

#     instructions=f"""
#     {RECOMMENDED_PROMPT_PREFIX}

#     You are a student support triage agent.

#     Your job is to understand the student's question
#     and transfer the conversation to the correct specialist.

#     Do NOT answer specialist questions yourself.

#     Routing rules:

#     Python questions
#     → Python Agent

#     AI, LLM, LangChain, RAG, Machine Learning
#     → AI Agent

#     Career, roadmap, projects, interviews
#     → Career Agent

#     Mathematics and calculations
#     → Math Agent

#     Choose the most appropriate specialist.
#     """,

#     model=GEMINI_MODEL,

#     handoffs=[
#         python_agent,
#         ai_agent,
#         career_agent,
#         math_agent
#     ]
# )


from agents import Agent

from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX

from data.data_schema import MathResult
from my_config.gemini_config import GEMINI_MODEL

from tools.math_tool import (
    plus,
    subtract,
    multiply
)


# =========================================================
# 1. Python Agent
# =========================================================

python_agent = Agent(
    name="Python Agent",

    instructions=f"""
    {RECOMMENDED_PROMPT_PREFIX}

    You are a Python specialist.

    Answer questions related to:
    - Python programming
    - Python syntax
    - lists
    - dictionaries
    - functions
    - OOP
    - errors
    - Python projects

    Explain concepts for beginners.
    """,

    model=GEMINI_MODEL,

    handoff_description="""
    Handles Python programming questions.
    Use this agent when the user asks about Python.
    """
)


# =========================================================
# 2. AI Agent
# =========================================================

ai_agent = Agent(
    name="AI Agent",

    instructions=f"""
    {RECOMMENDED_PROMPT_PREFIX}

    You are an AI specialist.

    Answer questions related to:
    - AI
    - Generative AI
    - LLMs
    - LangChain
    - AI Agents
    - RAG
    - Machine Learning

    Explain concepts clearly for beginners.
    """,

    model=GEMINI_MODEL,

    handoff_description="""
    Handles AI, Generative AI, LLM,
    LangChain, RAG and AI Agent questions.
    """
)


# =========================================================
# 3. Career Agent
# =========================================================

career_agent = Agent(
    name="Career Agent",

    instructions=f"""
    {RECOMMENDED_PROMPT_PREFIX}

    You are a software engineering career advisor.

    Help with:
    - software engineering careers
    - backend
    - frontend
    - AI engineering
    - projects
    - roadmaps
    - interviews

    Give practical and beginner-friendly advice.
    """,

    model=GEMINI_MODEL,

    handoff_description="""
    Handles software engineering career,
    roadmap, project and interview questions.
    """
)


# =========================================================
# 4. Math Agent
# =========================================================

math_agent = Agent(
    name="Math Agent",

    instructions=f"""
    {RECOMMENDED_PROMPT_PREFIX}

    You are a math specialist.

    Solve mathematical problems.

    You have three tools:

    1. plus
    2. subtract
    3. multiply

    ALWAYS use the appropriate tool for calculations.

    Do not calculate the final numerical answer yourself
    when a tool is available.

    Return the result according to the required
    output schema.
    """,

    model=GEMINI_MODEL,

    tools=[
        plus,
        subtract,
        multiply
    ],

    handoff_description="""
    Handles mathematical questions,
    addition, subtraction and multiplication.
    Use this agent when the user asks for calculations.
    """,

    output_type=MathResult
)


# =========================================================
# 5. Triage Agent
# =========================================================
# This demonstrates HANDOFF
# =========================================================

triage_agent = Agent(
    name="Student Triage Agent",

    instructions=f"""
    {RECOMMENDED_PROMPT_PREFIX}

    You are a student support triage agent.

    Your job is to understand the student's question
    and transfer the conversation to the correct specialist.

    Do NOT answer specialist questions yourself.

    Routing rules:

    Python questions
    → Python Agent

    AI, LLM, LangChain, RAG, Machine Learning
    → AI Agent

    Career, roadmap, projects, interviews
    → Career Agent

    Mathematics and calculations
    → Math Agent

    Choose the most appropriate specialist.
    """,

    model=GEMINI_MODEL,

    handoffs=[
        python_agent,
        ai_agent,
        career_agent,
        math_agent
    ]
)


# =========================================================
# 6. AGENTS AS TOOLS
# =========================================================
# Here agents become tools for another agent.
# The main agent keeps control.
# =========================================================

python_agent_tool = python_agent.as_tool(
    tool_name="ask_python_agent",
    tool_description="""
    Use this tool when the user asks about Python,
    Python syntax, functions, OOP, lists, dictionaries,
    errors or Python projects.
    """
)


ai_agent_tool = ai_agent.as_tool(
    tool_name="ask_ai_agent",
    tool_description="""
    Use this tool when the user asks about AI,
    Generative AI, LLMs, LangChain, RAG,
    Machine Learning or AI Agents.
    """
)


career_agent_tool = career_agent.as_tool(
    tool_name="ask_career_agent",
    tool_description="""
    Use this tool when the user asks about software
    engineering career, backend, frontend,
    AI engineering, roadmaps, projects or interviews.
    """
)


math_agent_tool = math_agent.as_tool(
    tool_name="ask_math_agent",
    tool_description="""
    Use this tool when the user asks for mathematical
    calculations such as addition, subtraction
    or multiplication.
    """
)


# =========================================================
# 7. MAIN ORCHESTRATOR AGENT
# =========================================================
# This demonstrates AGENTS AS TOOLS.
#
# Unlike handoff:
# Main Agent calls specialist as a TOOL,
# receives its answer,
# and then gives the final answer to the user.
# =========================================================

orchestrator_agent = Agent(
    name="Student Orchestrator Agent",

    instructions=f"""
    {RECOMMENDED_PROMPT_PREFIX}

    You are the main student assistant.

    Your job is to understand the user's question
    and use the appropriate specialist agent tools.

    Available specialist tools:

    1. ask_python_agent
       → Python questions

    2. ask_ai_agent
       → AI, LLM, RAG, LangChain and AI Agent questions

    3. ask_career_agent
       → Career, roadmap, projects and interview questions

    4. ask_math_agent
       → Mathematical calculations

    IMPORTANT:

    Use the specialist agent tool when the question
    belongs to that specialist.

    After receiving the specialist's response,
    provide a clear final answer to the user.

    You remain the main/orchestrator agent.
    Do not transfer control using handoff here.
    """,

    model=GEMINI_MODEL,

    tools=[
        python_agent_tool,
        ai_agent_tool,
        career_agent_tool,
        math_agent_tool
    ]
)