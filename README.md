# Six Agent Frameworks, Same Task

Six implementations of **the same task** across six agentic frameworks, so the
differences in philosophy and API are obvious when you diff them.

## The task

> Given a topic, research it and produce a short written report.

Every implementation uses:

- The **same two mock tools**: `web_search(query)` and `fetch_page(url)` — stubbed
  in `shared/tools.py` so the comparison is framework-shaped, not tool-shaped.
- The **same model**: Claude Sonnet via Amazon Bedrock
  (`us.anthropic.claude-sonnet-4-5-20250929-v1:0`).
- The **same input**: `TOPIC` env var (defaults to "the James Webb Space Telescope").
- The **same prompt contract**: see `shared/PROMPT.md`.

## What each implementation highlights

| Folder         | What it shows off                                                   |
|----------------|---------------------------------------------------------------------|
| `langchain/`   | `create_agent` — the one-liner, batteries-included tool-using agent |
| `langgraph/`   | Explicit graph: research node → write node, with typed state       |
| `crewai/`      | Role-playing agents (Researcher + Writer) collaborating on tasks   |
| `strands/`     | Model-driven loop — minimal code, decorator-based tools            |
| `llamaindex/`  | Event-driven `Workflow` with explicit steps and events             |
| `agentcore/`   | Wraps the Strands agent for serverless Bedrock deployment          |

Read them in that order — each folder has a `README.md` explaining the idea in
a paragraph and a single `main.py` under ~60 lines.

## Prerequisites

- Python 3.11+
- AWS credentials configured (`aws configure`) with Bedrock model access enabled
  for Claude Sonnet in `us-west-2` or `us-east-1`
- A virtualenv per folder is recommended, since framework dependency sets conflict

```bash
cd langchain  # or any folder
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

The `agentcore/` folder is **deploy-only** — running it locally doesn't demonstrate
anything (it's a deployment layer). See its README for deploy steps.

## Why these six?

Five are authoring frameworks with distinct philosophies. AgentCore is
deliberately different — it's a runtime / managed-services layer from AWS that
deploys agents built in *any* of the other frameworks. Including it makes the
point that "agent framework" means two different things in 2026: how you
**build** the agent, and how you **run** it in production.
