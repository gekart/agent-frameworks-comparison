"""
LangGraph implementation — the explicit graph.

What to notice: we define nodes, edges, and typed state. The research node
runs a tool-calling loop; the write node produces the final report.
This is deliberately more code than langchain/main.py — the value is that
every step is visible and you could insert HITL, checkpointing, or
conditional routing at any edge.

Compare to langchain/main.py (same task, ~30 lines, implicit loop).
"""
import os
import sys
from typing import TypedDict, Annotated

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from langchain_aws import ChatBedrockConverse
from langchain_core.messages import AnyMessage, HumanMessage, SystemMessage
from langchain_core.tools import tool
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

from shared.tools import web_search as _web_search, fetch_page as _fetch_page


# Wrap shared tools as LangChain tools
@tool
def web_search(query: str) -> str:
    """Search the web for information about a query."""
    return _web_search(query)


@tool
def fetch_page(url: str) -> str:
    """Fetch the contents of a web page."""
    return _fetch_page(url)


tools = [web_search, fetch_page]
llm = ChatBedrockConverse(
    model="us.anthropic.claude-sonnet-4-5-20250929-v1:0",
    region_name=os.getenv("AWS_REGION", "us-west-2"),
).bind_tools(tools)


class State(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]


def research(state: State) -> State:
    """Model decides: call a tool, or move on."""
    return {"messages": [llm.invoke(state["messages"])]}


def should_continue(state: State) -> str:
    last = state["messages"][-1]
    if getattr(last, "tool_calls", None):
        return "tools"
    return "write"


def write(state: State) -> State:
    """Final synthesis step — no tools, just produce the report."""
    plain_llm = ChatBedrockConverse(
        model="us.anthropic.claude-sonnet-4-5-20250929-v1:0",
        region_name=os.getenv("AWS_REGION", "us-west-2"),
    )
    prompt = SystemMessage(
        "Using the conversation above, write a ~200 word report with a "
        "title, 2-3 paragraphs, and a Sources section."
    )
    return {"messages": [plain_llm.invoke(state["messages"] + [prompt])]}


graph = StateGraph(State)
graph.add_node("research", research)
graph.add_node("tools", ToolNode(tools))
graph.add_node("write", write)
graph.add_edge(START, "research")
graph.add_conditional_edges("research", should_continue, {"tools": "tools", "write": "write"})
graph.add_edge("tools", "research")
graph.add_edge("write", END)
app = graph.compile()


if __name__ == "__main__":
    topic = os.getenv("TOPIC", "the James Webb Space Telescope")
    result = app.invoke({"messages": [HumanMessage(f"Research: {topic}")]})
    print(result["messages"][-1].content)
