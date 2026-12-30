import os
import requests
from ddgs import DDGS
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

load_dotenv()


@tool
def search_tool(query: str) -> str:
    """Search the web using DuckDuckGo for current information."""
    with DDGS() as ddgs:
        results = ddgs.text(query, max_results=5)
        if not results:
            return "No search results found."
        return "\n\n".join(
            f"{r['title']}: {r['body']} ({r['href']})" for r in results
        )


@tool
def get_weather_data(city: str) -> str:
    """Fetches the current weather data for a given city."""
    api_key = os.getenv("WEATHERSTACK_API_KEY")
    if not api_key:
        return "Weather API key missing. Use search_tool to check the weather instead."

    try:
        response = requests.get(
            "https://api.weatherstack.com/current",
            params={"access_key": api_key, "query": city},
            timeout=15,
        )
        if response.status_code == 429:
            return "Weather API rate limit (429) exceeded. Use search_tool to check the weather instead."
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        return f"Weather API request failed ({e}). Use search_tool to check the weather instead."


llm = ChatOpenAI(model="gpt-4o-mini")

agent = create_agent(
    model=llm,
    tools=[search_tool, get_weather_data],
    system_prompt=(
        "You are a helpful assistant that can search the web and fetch weather data. "
        "If get_weather_data fails or is rate-limited, fall back to search_tool."
    ),
)

response = agent.invoke(
    {"messages": [{"role": "user", "content": "what is top news? and delhi weather"}]}
)
print(response["messages"][-1].content)
