"""
LangChain implementation — the one-liner agent.

What to notice: create_agent takes a model, a list of tools, and a prompt.
That's it. No graph, no state, no roles. Under the hood it's a LangGraph
ReAct agent, but the authoring experience is "give me an agent that can
use these tools."

Compare the line count and API surface to langgraph/main.py — that's the
value trade: you give up explicit control over the loop.
"""
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from langchain.agents import create_agent
from langchain_aws import ChatBedrockConverse

from shared.tools import web_search, fetch_page

SYSTEM_PROMPT = (
    "You are a research assistant. Given a topic, use web_search and "
    "fetch_page to gather information, then produce a short report "
    "(~200 words) with a title, 2-3 paragraphs, and a Sources section."
)

agent = create_agent(
    model=ChatBedrockConverse(
        model="us.anthropic.claude-sonnet-4-5-20250929-v1:0",
        region_name=os.getenv("AWS_REGION", "us-west-2"),
    ),
    tools=[web_search, fetch_page],
    system_prompt=SYSTEM_PROMPT,
)

if __name__ == "__main__":
    topic = os.getenv("TOPIC", "the James Webb Space Telescope")
    result = agent.invoke({"messages": [{"role": "user", "content": f"Research: {topic}"}]})
    print(result["messages"][-1].content)
