"""
Strands implementation — the model-driven loop.

What to notice: the whole thing is roughly 15 lines. Define tools with
@tool, give them to Agent, call the agent. There is no graph, no role
config, no chain. Strands' thesis: modern models are so good that the
framework should stay out of the way.

The docstrings on the tool functions ARE the tool descriptions the model
sees — that's the only "prompt engineering" the framework imposes.

Compare to langgraph/main.py (same task, ~5x the code).
"""
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from strands import Agent, tool
from strands.models import BedrockModel

from shared.tools import web_search as _web_search, fetch_page as _fetch_page


@tool
def web_search(query: str) -> str:
    """Search the web for information about a query. Returns titles, URLs, and snippets."""
    return _web_search(query)


@tool
def fetch_page(url: str) -> str:
    """Fetch the full contents of a web page given its URL."""
    return _fetch_page(url)


agent = Agent(
    model=BedrockModel(
        model_id="us.anthropic.claude-sonnet-4-5-20250929-v1:0",
        region_name=os.getenv("AWS_REGION", "us-west-2"),
    ),
    tools=[web_search, fetch_page],
    system_prompt=(
        "You are a research assistant. Use web_search and fetch_page to "
        "gather information on the given topic, then produce a ~200 word "
        "report with a title, 2-3 paragraphs, and a Sources section."
    ),
)

if __name__ == "__main__":
    topic = os.getenv("TOPIC", "the James Webb Space Telescope")
    print(agent(f"Research: {topic}"))
