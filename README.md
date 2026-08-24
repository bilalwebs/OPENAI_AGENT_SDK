# OpenAI Agents SDK - Complete Learning Project

> A comprehensive hands-on project exploring the **OpenAI Agents SDK** — covering every core concept from basic agents to advanced guardrails, handoffs, streaming, and multi-model orchestration.

**Author:** Muhammad Bilal Hussain — *Full Stack Developer | AI Engineer*

---

## What This Project Covers

This project is a structured walkthrough of the **OpenAI Agents SDK** (`openai-agents`), demonstrated through a **Hotel Customer Care Assistant** for *Hotel Sannata*. Every concept is implemented as a separate, runnable example.

---

## Core Concepts

### 1. Basic Agent

The simplest form of an agent — just a name, instructions, and a model.

```python
from agents import Agent
from my_config.gemini_config import GEMINI_MODEL

assistant = Agent(
    name="Teacher Agent",
    instructions="You are a helpful programming teacher.",
    model=GEMINI_MODEL,
)
```

**File:** `my_agent/basic_agent.py`

---

### 2. Function Tools (`@function_tool`)

Tools let agents call external functions. Decorate any async/sync function with `@function_tool` to make it available.

```python
from agents import function_tool

@function_tool
async def plus(n1: int, n2: int) -> str:
    """Add two numbers together."""
    return f"{n1} + {n2} = {n1 + n2}"
```

**Files:** `tools/math_tool.py`, `tools/hotel_tool.py`, `tools/ctx_age.py`

---

### 3. Structured Output (`output_type`)

Agents can return typed, validated responses using Pydantic models instead of raw text.

```python
from pydantic import BaseModel

class MathResult(BaseModel):
    n1: int
    n2: int
    operation: str
    result: float

agent = Agent(
    name="Math Agent",
    instructions="Solve math problems using tools.",
    tools=[plus, subtract],
    output_type=MathResult,  # Agent returns structured JSON
)
```

**File:** `data/data_schema.py`, `my_agent/math_agent.py`

---

### 4. Handoff

Handoff lets a triage agent route conversations to specialized agents. The triage agent decides who handles the query and transfers control.

```python
from agents import Agent
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX

python_agent = Agent(
    name="Python Agent",
    instructions=f"{RECOMMENDED_PROMPT_PREFIX} You are a Python specialist.",
    model=GEMINI_MODEL,
    handoff_description="Handles Python programming questions.",
)

math_agent = Agent(
    name="Math Agent",
    instructions=f"{RECOMMENDED_PROMPT_PREFIX} You are a math specialist.",
    model=GEMINI_MODEL,
    handoff_description="Handles math questions.",
)

triage_agent = Agent(
    name="Triage Agent",
    instructions="Route to the correct specialist.",
    handoffs=[python_agent, math_agent],  # Handoff targets
)
```

**File:** `my_agent/student_agents.py`

---

### 5. Agents as Tools (`as_tool`)

Unlike handoff (which transfers control), `as_tool()` lets a main agent call a sub-agent as a tool — the main agent keeps control and receives the sub-agent's answer.

```python
python_agent_tool = python_agent.as_tool(
    tool_name="ask_python_agent",
    tool_description="Use this for Python questions."
)

orchestrator = Agent(
    name="Orchestrator",
    instructions="Use specialist tools to answer questions.",
    tools=[python_agent_tool, math_agent_tool],
)
```

**File:** `my_agent/student_agents.py`, `my_agent/agents_tools.py`

---

### 6. Context (`RunContextWrapper`)

Pass user-specific data (like name, age, role) into tools via context. The agent is typed with a context class.

```python
from dataclasses import dataclass
from agents import Agent, function_tool, RunContextWrapper

@dataclass
class UserContext:
    name: str
    age: int
    role: str

@function_tool
async def get_age(ctx: RunContextWrapper):
    """Get user age from context."""
    return f"{ctx.context['name']} is {ctx.context['age']} years old."

agent = Agent[UserContext](
    name="Assistant",
    instructions="Answer based on user context.",
    tools=[get_age],
)
```

**File:** `data/data_schema.py`, `tools/ctx_age.py`

---

### 7. Dynamic Instructions

Instructions can be functions instead of static strings — they receive context and generate personalized prompts at runtime.

```python
from agents import RunContextWrapper
from data.data_schema import UserContext

def dyna_instruction(ctx: RunContextWrapper[UserContext], agent):
    return f"""
    The user's name is {ctx.context.name}.
    The user's age is {ctx.context.age}.
    The user's role is {ctx.context.role}.
    Always respond clearly and politely.
    """
```

**File:** `instruction/dynamic_instruction.py`

---

### 8. Sessions (`SQLiteSession`)

Persist conversation history across runs using sessions. Conversations are stored in a SQLite database.

```python
from agents import Runner, SQLiteSession

session = SQLiteSession("conversation_123", "conversation.db")

while True:
    user_input = input("\nYou: ")
    if user_input == "exit":
        break

    result = Runner.run_sync(
        starting_agent=assistant,
        input=user_input,
        session=session,  # History persists between turns
    )
    print(result.final_output)
```

**File:** `main.py`

---

### 9. Guardrails

#### Input Guardrails
Block or filter incoming queries before they reach the agent.

```python
from agents import input_guardrail, GuardrailFunctionOutput, Runner

@input_guardrail
async def guardrails_input_function(ctx, agent, input):
    result = await Runner.run(guardrail_agent, input)
    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=not result.final_output.is_hotel_sannata_query,
    )
```

#### Output Guardrails
Filter the agent's generated output before returning it to the user.

```python
from agents import output_guardrail

@output_guardrail
async def guardrails_output_function(ctx, agent, output):
    result = await Runner.run(guardrail_agent, str(output))
    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=result.final_output.is_hotel_sannata_account_or_tax,
    )
```

#### Tool-Level Guardrails
Validate tool inputs and outputs at the tool level.

```python
from agents import tool_input_guardrail, tool_output_guardrail

@tool_input_guardrail
def check_tool_input(data):
    args = data.context.tool_arguments
    if "bank" in args.lower():
        return ToolGuardrailFunctionOutput.reject_content("Not allowed.")
    return ToolGuardrailFunctionOutput.allow()
```

**Files:** `guardrails/guardrails_input_function.py`, `guardrails/guardrails_output_function.py`, `guardrails/tool_guardrail.py`

---

### 10. Runner Methods

| Method | Description |
|---|---|
| `Runner.run_sync()` | Synchronous execution — blocks until complete |
| `Runner.run()` | Async execution — use with `await` |
| `Runner.run_streamed()` | Streaming execution — yields events in real-time |

---

### 11. Streaming

Stream agent responses token-by-token for real-time output.

```python
from agents import Runner, ItemHelpers
from openai.types.responses import ResponseTextDeltaEvent

async def main():
    result = Runner.run_streamed(
        starting_agent=assistant,
        input="2 + 2 = ?"
    )

    async for event in result.stream_events():
        if event.type == "run_item_stream_event":
            if event.item.type == "message_output_item":
                print(ItemHelpers.text_message_output(event.item))
```

**File:** `main.py`

---

### 12. Multi-Model Support

Configure and use multiple LLM providers (Gemini, Groq, OpenAI) through a unified OpenAI-compatible client.

```python
from agents import AsyncOpenAI, OpenAIChatCompletionsModel
from decouple import config

key = config('GEMINI_API_KEY')
base_url = config('BASE_URL_GEMINI')

client = AsyncOpenAI(api_key=key, base_url=base_url)

GEMINI_MODEL = OpenAIChatCompletionsModel(
    model="gemini-3.5-flash-lite",
    openai_client=client,
)
```

**Files:** `my_config/gemini_config.py`, `my_config/groq_config.py`

---

### 13. Tool Behavior Settings

Control how the agent behaves after calling tools.

```python
from agents import Agent, ModelSettings

agent = Agent(
    name="Agent",
    instructions="...",
    tools=[plus, subtract, multiply],
    # Stop at first tool call and return tool output
    tool_use_behavior="stop_on_first_tool",
    # Or run LLM again after tool call
    tool_use_behavior="run_llm_again",
    # Or stop at specific tools
    tool_use_behavior=StopAtTools(stop_at_tool_names=["multiply"]),
    # Control tool selection
    model_settings=ModelSettings(
        tool_choice="auto",        # auto | none | required | specific tool
        parallel_tool_calls=True,
    ),
)
```

---

### 14. Tracing

Control SDK tracing for debugging or disable it in production.

```python
from agents import set_tracing_disabled
set_tracing_disabled(True)
```

---

## Project Structure

```
openai-agent-sdk/
├── main.py                          # Entry point — streaming demo
├── pyproject.toml                   # Dependencies & project config
├── .env                             # API keys (not committed)
│
├── my_agent/                        # Agent definitions
│   ├── basic_agent.py               # Simplest agent example
│   ├── teacher_agent.py             # Handoff, context, session, runner demos
│   ├── student_agents.py            # Multi-agent handoff + orchestrator + as_tool
│   ├── agents_tools.py              # Translation orchestrator (agents as tools)
│   ├── math_agent.py                # Structured output example
│   ├── guardrails_agents.py         # Guardrail checking agent
│   └── my_agents.py                 # Hotel assistant with input/output guardrails
│
├── tools/                           # Function tools
│   ├── math_tool.py                 # plus, subtract, multiply
│   ├── hotel_tool.py                # Room availability with tool-level guardrails
│   └── ctx_age.py                   # Context-aware age tool
│
├── guardrails/                      # Guardrail implementations
│   ├── guardrails_input_function.py # Input guardrail
│   ├── guardrails_output_function.py# Output guardrail
│   └── tool_guardrail.py            # Tool input/output guardrails
│
├── instruction/                     # Dynamic instructions
│   └── dynamic_instruction.py       # Function-based personalized instructions
│
├── my_config/                       # Model configurations
│   ├── gemini_config.py             # Google Gemini setup
│   └── groq_config.py               # Groq setup
│
└── data/                            # Schemas & context
    └── data_schema.py               # MathResult, UserContext, MyDataOutput
```

---

## Setup

### Prerequisites

- Python 3.14+
- [uv](https://docs.astral.sh/uv/) package manager

### Install

```bash
uv sync
```

### Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_key
BASE_URL_GEMINI=https://generativelanguage.googleapis.com/v1beta/openai

GROQ_API_KEY=your_groq_key
BASE_URL_GROQ=https://api.groq.com/openai/v1
```

---

## Run

```bash
python main.py
```

Uncomment the desired demo in `main.py` (basic, handoff, context, session, guardrails, or streaming) and run.

---

## Quick Reference

| Concept | Decorator / Class | Purpose |
|---|---|---|
| Agent | `Agent()` | Core unit — name, instructions, model, tools |
| Tool | `@function_tool` | Expose a Python function as an agent tool |
| Structured Output | `output_type=Model` | Typed JSON response via Pydantic |
| Handoff | `handoffs=[agent]` | Route conversation to another agent |
| Agent as Tool | `agent.as_tool()` | Call sub-agent as tool (orchestrator pattern) |
| Input Guardrail | `@input_guardrail` | Block/filter user input before processing |
| Output Guardrail | `@output_guardrail` | Filter agent output before returning |
| Tool Guardrail | `@tool_input_guardrail` | Validate tool input/output |
| Context | `RunContextWrapper` | Pass data into tools and instructions |
| Dynamic Instructions | Function → str | Generate personalized prompts at runtime |
| Session | `SQLiteSession` | Persist conversation history |
| Streaming | `run_streamed()` | Real-time token-by-token output |
| Runner | `Runner.run_sync()` / `Runner.run()` | Execute agent runs |

---

## Tech Stack

- **OpenAI Agents SDK** (`openai-agents`)
- **Pydantic** — Structured output schemas
- **Python Decouple** — Environment variable management
- **Google Gemini** — Primary LLM model
- **Groq** — Secondary LLM model

---

## License

This project is for educational and learning purposes.

---

*Built by Muhammad Bilal Hussain — Full Stack Developer | AI Engineer*
