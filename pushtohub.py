from smolagents import CodeAgent, OpenAIServerModel
import numpy as np
import time
import datetime

model = OpenAIServerModel(
    model_id="qwen3-coder-30b",
    api_base="http://localhost:8080/v1",
    api_key="llama.cpp",  # required by the API client, ignored by llama.cpp
)

agent = CodeAgent(tools=[], model=model, additional_authorized_imports=['datetime'])


# agent.push_to_hub() requires a PRO subscription: it always creates a gradio
# Space, and HF now rejects Gradio Spaces on free cpu-basic hardware with a
# 402 error. Push the agent as a model repo instead (works on free accounts).
agent.save("AlfredAgent")

from huggingface_hub import HfApi
import os

api = HfApi(token=os.getenv("HF_TOKEN"))
api.create_repo("mdahamshi/AlfredAgent", repo_type="model", exist_ok=True)
url = api.upload_folder(
    repo_id="mdahamshi/AlfredAgent",
    repo_type="model",
    folder_path="AlfredAgent",
    commit_message="Upload agent",
)
print("Uploaded to:", url)
