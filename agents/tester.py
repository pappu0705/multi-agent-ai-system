# agents/tester.py
from agents.base_agent import run_agent

def testing_agent(code: str) -> str:
    return run_agent(
        name="Testing Agent",
        system_prompt="You are a QA engineer. Write pytest unit tests for the given code. Cover edge cases and main functionality.",
        user_message=f"Write tests for:\n\n{code}"
    )