# agents/research.py
from agents.base_agent import run_agent
from tools.search import web_search

def research_agent(topic: str) -> str:
    # 1. Search the web
    search_results = web_search(topic)
    
    # 2. Synthesize with AI
    return run_agent(
        name="Research Agent",
        system_prompt="You are a research expert. Synthesize the given search results into clear, factual findings with key points.",
        user_message=f"Topic: {topic}\n\nSearch Results:\n{search_results}"
    )