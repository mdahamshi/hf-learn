from smolagents import ToolCallingAgent, WebSearchTool, OpenAIServerModel

model = OpenAIServerModel(
    model_id="qwen3-coder-30b",
    api_base="http://localhost:8080/v1",
    api_key="llama.cpp",  # required by the API client, ignored by llama.cpp
)
agent = ToolCallingAgent(tools=[WebSearchTool()], model=model)

agent.run("Search for the best music recommendations for a party at the Wayne's mansion.")