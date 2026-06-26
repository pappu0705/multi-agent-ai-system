# agents/task_manager.py
from agents.base_agent import run_agent

def task_manager_agent(goal: str) -> str:
    return run_agent(
        name="Task Manager Agent",
        system_prompt="You are a productivity expert. Break the goal into a prioritized task list with time estimates and clear next actions.",
        user_message=f"Goal: {goal}"
    )