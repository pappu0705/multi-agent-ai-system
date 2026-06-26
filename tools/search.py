# tools/search.py

from ddgs import DDGS

def web_search(query: str, max_results: int = 5) -> str:
    """Runs a web search and returns formatted text results."""
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=max_results):
            results.append(f"- {r['title']}: {r['body']}")
    return "\n".join(results) if results else "No results found."