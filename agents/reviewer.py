# agents/reviewer.py
from agents.base_agent import run_agent

def review_agent(code: str) -> str:
    return run_agent(
        name="Code Review Agent",
        system_prompt="You are a senior code reviewer. Check for bugs, security issues, and style problems. Give specific, actionable feedback.",
        user_message=f"Review this code:\n\n{code}"
    )