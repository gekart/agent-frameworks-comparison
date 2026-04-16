# LlamaIndex

**Philosophy:** event-driven workflows, data-centric agents.

LlamaIndex started as the RAG framework and has grown agents on top. Its
agent story centers on **Workflows**: async, event-driven step functions
where each `@step` method consumes one event type and emits another. The
DAG is inferred from type signatures — there's no explicit `add_edge()`.

This example has two steps:

- `research` — runs a `FunctionAgent` with the tools, emits `ResearchDone`
- `write` — consumes `ResearchDone`, produces the report

**Shines when:** the agent needs to reason over documents. LlamaIndex's
sweet spot remains parsing, chunking, embedding, and retrieving from
arbitrary data — and Workflows let you mix RAG steps with agent steps in
one async pipeline. Swap the mock tools here for a `QueryEngineTool` over
a PDF and you've got agentic RAG.

**Compare to:** `langgraph/` — both model multi-step flows explicitly, but
LangGraph thinks in nodes+edges while LlamaIndex thinks in events.

## Run

```bash
pip install -r requirements.txt
TOPIC="quantum computing" python main.py
```
