# LangChain

**Philosophy:** batteries-included. Give it a model, tools, and a prompt — get
an agent.

`create_agent` is the modern entry point (as of LangChain 1.0). It returns a
compiled agent that runs a ReAct-style loop: the model decides which tool to
call, the framework handles the plumbing.

**Shines when:** you want a capable tool-using agent with minimal code, and
don't need fine-grained control over *how* the agent reasons.

**Compare to:** `langgraph/` — same model, same tools, but you write the loop
yourself.

## Run

```bash
pip install -r requirements.txt
TOPIC="quantum computing" python main.py
```
