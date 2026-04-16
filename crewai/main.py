"""
CrewAI implementation — the role-playing crew.

What to notice: you define agents by *who they are* (role, goal, backstory),
not by what code they run. Then you define tasks and let the Crew orchestrate.

This example has two agents — a Researcher and a Writer — collaborating
sequentially on two tasks. The Researcher uses the tools; the Writer
receives its output as context and produces the final report.

Compare to langgraph/main.py: both are "multi-step", but LangGraph models
it as a state machine and CrewAI models it as a team.
"""
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from crewai import Agent, Crew, Task, LLM, Process
from crewai.tools import tool

from shared.tools import web_search as _web_search, fetch_page as _fetch_page


@tool("web_search")
def web_search(query: str) -> str:
    """Search the web for information about a query."""
    return _web_search(query)


@tool("fetch_page")
def fetch_page(url: str) -> str:
    """Fetch the contents of a web page."""
    return _fetch_page(url)


llm = LLM(
    model="bedrock/us.anthropic.claude-sonnet-4-5-20250929-v1:0",
    aws_region_name=os.getenv("AWS_REGION", "us-west-2"),
)

researcher = Agent(
    role="Research Analyst",
    goal="Find accurate, relevant information on any topic",
    backstory=(
        "A meticulous analyst with a nose for primary sources. You always "
        "verify claims by fetching the pages behind search snippets."
    ),
    tools=[web_search, fetch_page],
    llm=llm,
)

writer = Agent(
    role="Technical Writer",
    goal="Turn research notes into clear, concise reports",
    backstory=(
        "A writer who prizes clarity over cleverness. Short paragraphs, "
        "plain language, always cite sources."
    ),
    llm=llm,
)

topic = os.getenv("TOPIC", "the James Webb Space Telescope")

research_task = Task(
    description=f"Research the topic: {topic}. Use the tools to gather facts and source URLs.",
    expected_output="Bullet-point notes with source URLs.",
    agent=researcher,
)

write_task = Task(
    description="Turn the research notes into a ~200 word report with a title, 2-3 paragraphs, and a Sources section.",
    expected_output="Markdown report.",
    agent=writer,
    context=[research_task],
)

crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, write_task],
    process=Process.sequential,
)

if __name__ == "__main__":
    print(crew.kickoff())
