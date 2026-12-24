import os
from dotenv import load_dotenv
from huggingface_hub import HfApi
from smolagents import CodeAgent, Tool, OpenAIServerModel

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")
REPO_ID = "mdahamshi/party_theme_tool"

if not HF_TOKEN:
    raise ValueError("HF_TOKEN is missing from your .env file")


# Local LLM configuration
model = OpenAIServerModel(
    model_id="qwen3-coder-30b",
    api_base="http://localhost:8080/v1",
    api_key="llama.cpp",
)


# Custom superhero party theme tool
class SuperheroPartyThemeTool(Tool):
    name = "superhero_party_theme_generator"

    description = """
    This tool suggests creative superhero-themed party ideas
    based on a category.
    It returns a unique party theme idea.
    """

    inputs = {
        "category": {
            "type": "string",
            "description": (
                "The type of superhero party "
                "(e.g., classic heroes, villain masquerade, "
                "futuristic Gotham)."
            ),
        }
    }

    output_type = "string"

    def forward(self, category: str) -> str:
        themes = {
            "classic heroes": (
                "Justice League Gala: Guests come dressed as "
                "their favorite DC heroes with themed cocktails "
                "like The Kryptonite Punch."
            ),
            "villain masquerade": (
                "Gotham Rogues' Ball: A mysterious masquerade "
                "where guests dress as classic Batman villains."
            ),
            "futuristic gotham": (
                "Neo-Gotham Night: A cyberpunk-style party inspired "
                "by Batman Beyond, with neon decorations and "
                "futuristic gadgets."
            ),
        }

        return themes.get(
            category.lower(),
            "Theme not found. Try classic heroes, "
            "villain masquerade, or futuristic Gotham.",
        )


# Initialize tool and agent
party_theme_tool = SuperheroPartyThemeTool()

agent = CodeAgent(
    tools=[party_theme_tool],
    model=model,
)


# Publish tool source to Hugging Face
def push_tool_to_hub():
    api = HfApi(token=HF_TOKEN)

    api.create_repo(
        repo_id=REPO_ID,
        repo_type="model",
        private=False,
        exist_ok=True,
    )

    api.upload_file(
        path_or_fileobj=__file__,
        path_in_repo="party_theme_tool.py",
        repo_id=REPO_ID,
        repo_type="model",
    )

    print(f"Successfully published tool: https://huggingface.co/{REPO_ID}")


if __name__ == "__main__":
    push_tool_to_hub()