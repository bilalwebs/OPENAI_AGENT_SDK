# OpenAI Agents SDK - Hotel Customer Care Assistant

A learning project exploring the OpenAI Agents SDK with multi-model support (Gemini + Groq), tool calling, handoffs, guardrails, and structured output.

## Features

- **Hotel Customer Care Assistant** - Interactive chatbot for Hotel Sannata
- **Input/Output Guardrails** - Filters non-hotel queries and blocks restricted content
- **Tool-Level Guardrails** - Validates tool arguments and outputs
- **Multi-Model Support** - Gemini for main agent, Groq for math/orchestration agents
- **Structured Output** - Pydantic schemas for typed responses
- **Agent-as-Tool Pattern** - Orchestrator delegates to specialized sub-agents
- **Dynamic Instructions** - Context-aware agent instructions

## Setup

```bash
# Install dependencies
uv sync

# Set up environment variables in .env
GEMINI_API_KEY=your_key
GEMINI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai
GROQ_API_KEY=your_key
GROQ_BASE_URL=https://api.groq.com/openai/v1
```

## Usage

```bash
python main.py
```

Type `exit` to quit the interactive session.

## Project Structure

```
main.py                  - Entry point (interactive chat loop)
my_agent/                - Agent definitions
my_config/               - Model configurations (Gemini, Groq)
tools/                   - Function tools (hotel, math, context)
guardrails/              - Input/output/tool guardrails
data/                    - Pydantic schemas and context
instruction/             - Dynamic instruction builder
```
