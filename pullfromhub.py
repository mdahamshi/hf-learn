# Pull the agent back from the Hub and run it.
# Notes:
# - from_hub() only downloads repo_type="space"; our agent is a model repo,
#   so we use snapshot_download(repo_type="model") + CodeAgent.from_folder().
# - agent.json stores only model_id (smolagents strips api_base/api_key when
#   saving), so we attach our own model object after loading.
import os

# smolagents strips api_key when saving, so from_folder rebuilds an OpenAI
# client with no credentials and crashes before we can swap the model.
# A placeholder key gets the constructor through; the real model (with the
# correct api_base) is attached right below. llama.cpp ignores the key anyway.
os.environ.setdefault("OPENAI_API_KEY", "llama.cpp")

from smolagents import CodeAgent, OpenAIServerModel
from huggingface_hub import snapshot_download

folder = snapshot_download(
    "mdahamshi/AlfredAgent",
    repo_type="model",
    token=os.getenv("HF_TOKEN"),
)

alfred_agent = CodeAgent.from_folder(folder)
alfred_agent.model = OpenAIServerModel(
    model_id="qwen3-coder-30b",
    api_base="http://localhost:8080/v1",
    api_key="llama.cpp",  # required by the API client, ignored by llama.cpp
)

answer = alfred_agent.run(
    "Give me the best playlist for a party at Wayne's mansion. "
    "The party idea is a 'villain masquerade' theme"
)
print(answer)
