# agents/coder.py
from agents.base_agent import run_agent

def coding_agent(task: str) -> str:
    return run_agent(
        name="Coding Agent",
        system_prompt=(
            "You are an expert Python developer. The user will describe a program "
            "they want built. Write complete, working, runnable Python code that "
            "fulfills their exact request. If they ask for a 'user interface', use "
            "Python's built-in tkinter library to build a real GUI window. "
            "Return only the code, fully commented, ready to run."
        ),
        user_message=task
    )