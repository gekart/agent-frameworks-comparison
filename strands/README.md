# Strands

**Philosophy:** the model is the orchestrator. Framework stays out of the way.

Strands' bet is that modern tool-calling models (Claude, GPT-4+, Nova) are
good enough that you don't need to encode reasoning as graphs, roles, or
chains. You just give the model tools and let it loop.

Notice what's *not* in `main.py`: no graph, no roles, no chain, no routing,
no state schema. Just tools + a system prompt + an agent. The `@tool`
decorator reads the function's docstring and uses it as the tool description
for the model.

**Shines when:** your task is "give an agent tools and let it figure things
out." Also: first-class AWS Bedrock, tight MCP integration, easy to deploy
to AgentCore (see `../agentcore/`).

**Compare to:** `langchain/` — similar minimalism, but Strands is more
opinionated about "no hidden abstractions" and is built by AWS to be the
natural pairing for Bedrock + AgentCore.

## Run

```bash
pip install -r requirements.txt
TOPIC="quantum computing" python main.py
```
