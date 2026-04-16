# CrewAI

**Philosophy:** role-playing collaboration. Design the team, not the flow.

Agents are defined by `role`, `goal`, and `backstory` — prose that steers how
the model behaves. Tasks are assigned to agents, and a `Crew` orchestrates
them (sequentially by default, or hierarchically with a manager agent).

This example has a Researcher (uses tools) and a Writer (writes the report).
The Writer gets the Researcher's output as `context` automatically.

**Shines when:** the task genuinely decomposes into distinct roles and you
want the "specialist agents" mental model — content pipelines, marketing
teams, customer support with escalation. Production users include PwC and
General Assembly.

**Compare to:** `langgraph/` — same multi-step structure, but CrewAI hides
the graph behind the `Process` abstraction and lets you think in roles.

## Run

```bash
pip install -r requirements.txt
TOPIC="quantum computing" python main.py
```

Note: Claude Sonnet 4.5 on Bedrock requires cross-region inference (the
`us.` prefix in the model ID).
