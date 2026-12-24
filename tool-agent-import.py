from smolagents import CodeAgent, load_tool, OpenAIServerModel

image_generation_tool = load_tool(
    "m-ric/text-to-image",
    trust_remote_code=True
)

model = OpenAIServerModel(
    model_id="qwen3-coder-30b",
    api_base="http://localhost:8080/v1",
    api_key="llama.cpp",
)

agent = CodeAgent(
    tools=[image_generation_tool],
    model=model,
)

agent.run("Generate an image of a luxurious superhero-themed party at Wayne Manor with made-up superheros.")