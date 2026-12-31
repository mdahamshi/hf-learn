import os
from smolagents import ToolCollection, CodeAgent
from mcp import StdioServerParameters
from smolagents import OpenAIServerModel


model = OpenAIServerModel(
    model_id="qwen3-coder-30b",
    api_base="http://localhost:8080/v1",
    api_key="llama.cpp",
)

server_parameters = StdioServerParameters(
    command="uvx",
    # pubmedmcp imports `mcp.server.fastmcp`, removed in mcp 2.x -> pin mcp<2
    args=["--quiet", "--with", "mcp<2", "pubmedmcp@0.1.3"],
    env={"UV_PYTHON": "3.12", **os.environ},
)

with ToolCollection.from_mcp(server_parameters, trust_remote_code=True) as tool_collection:
    agent = CodeAgent(tools=[*tool_collection.tools], model=model, add_base_tools=True)
    agent.run("Please find a remedy for hangover.")