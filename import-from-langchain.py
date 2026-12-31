from dotenv import load_dotenv

load_dotenv()

from langchain_community.agent_toolkits.load_tools import load_tools

from smolagents import CodeAgent, OpenAIServerModel, Tool

model = OpenAIServerModel(
    model_id="qwen3-coder-30b",
    api_base="http://localhost:8080/v1",
    api_key="llama.cpp",
)
search_tool = Tool.from_langchain(load_tools(["serpapi"])[0])

agent = CodeAgent(tools=[search_tool], model=model)

agent.run("Search for luxury entertainment ideas for a superhero-themed event, such as live performances and interactive experiences.")