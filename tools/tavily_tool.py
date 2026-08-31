from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("TAVILY_API_KEY")


def tavily_search(query: str):
    if not API_KEY:
        return "Hotel search unavailable: TAVILY_API_KEY is missing from environment configuration."

    try:
        client = TavilyClient(api_key=API_KEY)
        response = client.search(
            query=query,
            max_results=5
        )

        results = []
        for i, r in enumerate(response.get("results", []), 1):
            title = r.get("title", "Unknown")
            url = r.get("url", "")
            snippet = r.get("content", "").strip()
            if len(snippet) > 300:
                snippet = snippet[:300].rsplit(" ", 1)[0] + "..."

            results.append(f"{i}. **{title}**\n   {url}\n   {snippet}")

        if not results:
            return "No hotel search results found."

        return "\n\n".join(results)
    except Exception as err:
        return f"Hotel search error: {err}"
