# LangGraph

**Philosophy:** explicit graph, typed state, full control.

You define nodes (functions), edges (transitions), and a state schema.
The framework is the runtime; you own the control flow.

This example has three nodes — `research`, `tools`, `write` — with a
conditional edge that loops the research/tools cycle until the model stops
calling tools, then transitions to a final write step.

**Shines when:** you need durability (checkpointing), human-in-the-loop
approvals, conditional branching, or any workflow that doesn't reduce to
"let the model keep calling tools until done." Klarna, Replit, and Uber use
LangGraph in production for exactly these reasons.

**Compare to:** `langchain/` — same task, fewer lines, but the loop is hidden.

## Run

```bash
pip install -r requirements.txt
TOPIC="quantum computing" python main.py
```
