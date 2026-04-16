"""
LlamaIndex implementation — the event-driven Workflow.

What to notice: steps are methods decorated with @step. Each step consumes
one event type and emits another. The framework figures out the DAG from
the type signatures. No explicit graph.add_edge() calls — the events ARE
the edges.

This example defines two steps:
  - research: FunctionAgent uses tools, emits a ResearchDone event
  - write: consumes ResearchDone, produces the final report

Compare to langgraph/main.py: both model multi-step flows, but LangGraph
is node+edge explicit, LlamaIndex is event-driven and async-native.
LlamaIndex's sweet spot remains RAG, so the FunctionAgent plays nicely
with QueryEngineTools built on documents.
"""
import asyncio
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from llama_index.core.agent.workflow import FunctionAgent
from llama_index.core.tools import FunctionTool
from llama_index.core.workflow import (
    Event, StartEvent, StopEvent, Workflow, step, Context,
)
from llama_index.llms.bedrock_converse import BedrockConverse

from shared.tools import web_search, fetch_page

llm = BedrockConverse(
    model="us.anthropic.claude-sonnet-4-5-20250929-v1:0",
    region_name=os.getenv("AWS_REGION", "us-west-2"),
)


class ResearchDone(Event):
    notes: str


class ResearchReportFlow(Workflow):
    @step
    async def research(self, ctx: Context, ev: StartEvent) -> ResearchDone:
        agent = FunctionAgent(
            tools=[
                FunctionTool.from_defaults(fn=web_search),
                FunctionTool.from_defaults(fn=fetch_page),
            ],
            llm=llm,
            system_prompt="Gather facts and source URLs on the topic. Be thorough.",
        )
        notes = await agent.run(f"Research: {ev.topic}")
        return ResearchDone(notes=str(notes))

    @step
    async def write(self, ctx: Context, ev: ResearchDone) -> StopEvent:
        prompt = (
            "Using the notes below, write a ~200 word report with a title, "
            "2-3 paragraphs, and a Sources section.\n\n"
            f"Notes:\n{ev.notes}"
        )
        resp = await llm.acomplete(prompt)
        return StopEvent(result=str(resp))


async def main():
    topic = os.getenv("TOPIC", "the James Webb Space Telescope")
    flow = ResearchReportFlow(timeout=120)
    result = await flow.run(topic=topic)
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
