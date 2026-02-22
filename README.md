# Planning Agent

A conversational CLI agent that helps users create and refine plans through natural language interactions. Built with Python and OpenAI-compatible SDK.

## Setup & Run

### Prerequisites

- Python 3.11 or higher
- uv (recommended) or pip

### Installation

```bash
# Clone the repository
git clone https://github.com/your-username/Planning-agent-assignment.git
cd Planning-agent-assignment

# Using uv (recommended)
uv sync

# or Using pip
pip install -r requirements.txt
```

### Configuration
Create a `.env` file in the project root:

```env
API_KEY=your_api_key
BASE_URL=your_base_url
MODEL_NAME=your_model_name
```

### Running the Agent

```bash
uv run planning-agent

# Or alternatively
uv run python -m planning_agent.main
```

Type `exit` to quit.

### Running Tests

```bash
uv run pytest tests/ -v
```

## Dependencies
  - openai — LLM API calls with function calling
  - rich — Terminal formatting (panels, colors, diffs)
  - tiktoken — Token counting for context management
  - python-dotenv — Environment variable loading
  - pytest — Testing framework

## Design Decisions

### 1. Two-Loop Agent Architecture

The agent uses a two-loop architecture:

- Outer Loop: Manages the user conversation flow and state.
- Inner Loop: Handles function calls and LLM interactions where LLM decides whether to use a tool or respond to the user. No hardcoded routing logic; the model drives the conversation.

### 2. Schema-as-Guardrails

The agent uses schema-as-guardrails to enforce data integrity and proper data flow. The LLM must produce valid JSON matching the schema to call a tool. This is the primary quality guardrail — no extra Python validation needed.

### 3. Full Plan Replacement over Granular Edits

update_plan replaces the entire plan rather than patching individual fields. This simplifies versioning — every version is a complete snapshot. Diffs are computed by comparing consecutive snapshots.

### 4. External Plan State via Tools

The plan is stored on disk as JSON, accessed via read_plan tool. It's decoupled from conversation context, so it survives compression. The LLM never loses access to the plan even after context is compressed.

### 5. JSON Internal + Markdown Display

Plans are stored as JSON (structured, easy to version/diff) but displayed as rich-formatted panels in the CLI (readable for humans).

### 6. Threshold-Based Context Compression

When token count exceeds 75% of the 8K budget (6000 tokens), older messages are summarized via LLM while preserving key decisions, requirements, and user preferences. Recent messages (from last user input onward) are kept intact.

### 7. Summarization from Existing Design

Three summary types without extra complexity: plan summary (from tool schema field), change summary (from update_plan field), executive conversation summary (dedicated tool using LLM).

## Project Structure

```
planning_agent/
├── agent.py          # Agent loop — outer (user input) + inner (tool calling)
├── tools.py          # Tool schemas + routing
├── plan_manager.py   # Plan CRUD, versioning, diff computation
├── context.py        # Token counting, threshold check, compression
├── display.py        # Rich CLI formatting — plan panels, colored diffs
├── models.py         # Pydantic data models (Step, Plan, Version, Session)
├── prompts.py        # System prompt, compression prompt, summary prompt
├── config.py         # Constants — token limits, API config, file paths
└── main.py           # Entry point
tests/
├── test_models.py
├── test_plan_manager.py
├── test_context.py
```