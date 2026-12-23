import importlib.resources  # noqa: F401  # needed on Python 3.14: smolagents uses importlib.resources without importing it

from ddgs import DDGS
from smolagents import CodeAgent, DuckDuckGoSearchTool, OpenAIServerModel


class FallbackSearchTool(DuckDuckGoSearchTool):
    """web_search that falls back to other engines when DuckDuckGo is throttled.

    DuckDuckGo (and Brave/Startpage) rate-limit bursts of automated queries
    (HTTP 202/429); when every engine in ddgs' default "auto" set fails, ddgs
    raises DDGSException("No results found."). The google/yahoo/mullvad
    backends keep working, so rotate until one returns results.
    """

    def __init__(self, backends: tuple[str, ...] = ("google", "yahoo", "mullvad", "duckduckgo"), **kwargs):
        super().__init__(**kwargs)
        self.backends = backends

    def forward(self, query: str) -> str:
        self._enforce_rate_limit()
        last_error: Exception | None = None
        for backend in self.backends:
            try:
                results = DDGS(timeout=6).text(query, backend=backend, max_results=self.max_results)
            except Exception as error:  # throttled/blocked/timed-out engine
                last_error = error
                continue
            if results:
                formatted = [f"[{r['title']}]({r['href']})\n{r['body']}" for r in results]
                return "## Search Results\n\n" + "\n\n".join(formatted)
        raise Exception(f"No results found for {query!r} on any backend ({last_error})")


agent = CodeAgent(
    tools=[FallbackSearchTool(rate_limit=0.33)],
    model=OpenAIServerModel(
        model_id="qwen3-coder-30b",
        api_base="http://localhost:8080/v1",
        api_key="llama.cpp",  # required by the API client, ignored by llama.cpp
    ),
    executor_kwargs={"timeout_seconds": 120},  # default 30s is tight when several backends are throttled
)

agent.run("Search for the best music recommendations for a party at the Wayne's mansion.")
