"""
AgentCore implementation — the deployment layer, not a framework.

What to notice: AgentCore is NOT a way to author agents. It's a serverless
runtime + managed services (Memory, Code Interpreter, Browser, Gateway,
Identity, Observability) that hosts agents built in any framework.

This file is the Strands agent from ../strands/main.py, wrapped in a
BedrockAgentCoreApp. The wrapper turns the agent into a production-ready
HTTP server with health checks, streaming, session isolation, and IAM.

Same agent logic. Same tools. What changed is how it runs.

You do NOT run this locally in a useful way — the point is deployment.
See README.md for the deploy steps.
"""
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from bedrock_agentcore import BedrockAgentCoreApp
from strands import Agent, tool
from strands.models import BedrockModel

from shared.tools import web_search as _web_search, fetch_page as _fetch_page


@tool
def web_search(query: str) -> str:
    """Search the web for information about a query."""
    return _web_search(query)


@tool
def fetch_page(url: str) -> str:
    """Fetch the contents of a web page."""
    return _fetch_page(url)


agent = Agent(
    model=BedrockModel(
        model_id="us.anthropic.claude-sonnet-4-5-20250929-v1:0",
        region_name=os.getenv("AWS_REGION", "us-west-2"),
    ),
    tools=[web_search, fetch_page],
    system_prompt=(
        "You are a research assistant. Use web_search and fetch_page to "
        "gather information, then produce a ~200 word report with a title, "
        "2-3 paragraphs, and a Sources section."
    ),
)

# The only difference from strands/main.py: these four lines.
app = BedrockAgentCoreApp()


@app.entrypoint
def invoke(payload: dict) -> str:
    topic = payload.get("topic", "the James Webb Space Telescope")
    return str(agent(f"Research: {topic}"))


if __name__ == "__main__":
    app.run()
