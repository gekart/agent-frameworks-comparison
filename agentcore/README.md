# AgentCore (Amazon Bedrock)

**Philosophy:** not a framework. A managed runtime for agents built in
frameworks.

This is the odd one out in the comparison. LangChain, LangGraph, CrewAI,
Strands, and LlamaIndex all answer the question *"how do I build an agent?"*
AgentCore answers a different question: *"how do I run one in production?"*

Diff this file against `../strands/main.py`. The agent is **identical**.
What's added:

```python
from bedrock_agentcore import BedrockAgentCoreApp

app = BedrockAgentCoreApp()

@app.entrypoint
def invoke(payload):
    return str(agent(f"Research: {payload['topic']}"))
```

That wrapper turns the function into a serverless HTTP endpoint on
**AgentCore Runtime** with:

- Session isolation (each conversation gets its own microVM)
- Up to 8-hour execution (agents can run long-horizon tasks)
- Built-in streaming, IAM, and observability
- Access to AgentCore **Memory** (persistent context), **Code Interpreter**
  (sandboxed Python), **Browser** (managed Chromium), **Gateway** (turn any
  API into an MCP tool), and **Identity** (OAuth for agent tools)

AgentCore is framework-agnostic. You could swap in the LangGraph, CrewAI,
or LlamaIndex agent from this repo with the same wrapper pattern.

## Shines when

You've prototyped an agent in any framework and need to run it for real users
— with auth, memory, scaling, and compliance — without building the
infrastructure yourself.

## Deploy

You cannot meaningfully run this locally. AgentCore requires AWS:

```bash
pip install -r requirements.txt

# Configure the deployment (creates a config file and IAM role)
agentcore configure --entrypoint main.py

# Deploy to AgentCore Runtime
agentcore launch

# Invoke the deployed agent
agentcore invoke '{"topic": "quantum computing"}'
```

The first `launch` builds a container, pushes it to ECR, and creates the
Runtime. Subsequent launches are fast. See the
[AgentCore CLI docs](https://github.com/aws/agentcore-cli) for the full
command reference.

Your AWS account needs Bedrock model access for
`us.anthropic.claude-sonnet-4-5-20250929-v1:0` and AgentCore must be
available in your region (check the
[AgentCore regions docs](https://docs.aws.amazon.com/bedrock-agentcore/)).

## Cost note

AgentCore Runtime is consumption-priced (~$0.09/vCPU-hour + $0.01/GB-hour),
charged only during active processing. For a demo agent idle most of the
time, cost is negligible. Don't forget to tear down:

```bash
agentcore destroy
```
