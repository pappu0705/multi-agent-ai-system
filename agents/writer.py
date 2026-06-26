# agents/writer.py
from agents.base_agent import run_agent

def writer_agent(research: str, format: str = "blog post") -> str:
    return run_agent(
        name="Writer Agent",
        system_prompt=f"You are a professional content writer. Turn research findings into a well-structured {format}.",
        user_message=f"Research:\n{research}"
    )