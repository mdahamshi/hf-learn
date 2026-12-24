import os
from langfuse import get_client
from dotenv import load_dotenv
from openinference.instrumentation.smolagents import SmolagentsInstrumentor

load_dotenv()
langfuse = get_client()
 
# Verify connection
if langfuse.auth_check():
    print("Langfuse client is authenticated and ready!")
else:
    print("Authentication failed. Please check your credentials and host.")
SmolagentsInstrumentor().instrument()
# agent.json stores only model_id (smolagents strips api_base/api_key when
# saving), so from_folder rebuilds an OpenAI client with no credentials and
# crashes before we can swap the model. A placeholder key gets the constructor
# through; the real model (with the correct api_base) is attached right below.
# llama.cpp ignores the key anyway.
os.environ.setdefault("OPENAI_API_KEY", "llama.cpp")

from pathlib import Path

from smolagents import CodeAgent, OpenAIServerModel

alfred_agent = CodeAgent.from_folder(Path(__file__).parent / "AlfredAgent")
alfred_agent.model = OpenAIServerModel(
    model_id="qwen3-coder-30b",
    api_base="http://localhost:8080/v1",
    api_key="llama.cpp",  # required by the API client, ignored by llama.cpp
)

alfred_agent.run("Give me the best playlist for a party at Wayne's mansion. The party idea is a 'villain masquerade' theme")