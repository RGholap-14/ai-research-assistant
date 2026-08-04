import os
import requests

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")


def search_web(query):

    url = "https://api.tavily.com/search"

    payload = {
        "api_key": TAVILY_API_KEY,
        "query": query,
        "search_depth": "basic",
        "max_results": 3
    }

    response = requests.post(url, json=payload)

    response.raise_for_status()

    return response.json()