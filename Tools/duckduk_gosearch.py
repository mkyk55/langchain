from ddgs.exceptions import DDGSException
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.utilities.duckduckgo_search import DuckDuckGoSearchAPIWrapper


def run_duckduckgo_search(query: str) -> str:
    primary_search = DuckDuckGoSearchRun(
        api_wrapper=DuckDuckGoSearchAPIWrapper(backend="auto")
    )
    try:
        return primary_search.invoke(query)
    except DDGSException as error:
        print(f"Primary DuckDuckGo search failed ({error}). Retrying with html backend...")
        fallback_search = DuckDuckGoSearchRun(
            api_wrapper=DuckDuckGoSearchAPIWrapper(backend="html")
        )
        return fallback_search.invoke(query)


if __name__ == "__main__":
    print(run_duckduckgo_search("Ramboll"))