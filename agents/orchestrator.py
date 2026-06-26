# agents/orchestrator.py
from agents.research import research_agent
from agents.writer import writer_agent
from agents.coder import coding_agent
from agents.reviewer import review_agent
from agents.tester import testing_agent
from agents.task_manager import task_manager_agent

def orchestrator(user_input: str) -> str:
    """Routes the task to the right agents and combines results."""
    
    user_lower = user_input.lower()
    
    # Research + Content pipeline
    if any(word in user_lower for word in ["research", "write", "article", "blog"]):
        print("→ Research Agent running...")
        research = research_agent(user_input)
        
        print("→ Writer Agent running...")
        content = writer_agent(research)
        
        return f"RESEARCH:\n{research}\n\nCONTENT:\n{content}"
    
    # Software Dev pipeline
    elif any(word in user_lower for word in ["code", "build", "function", "script"]):
        print("→ Coding Agent running...")
        code = coding_agent(user_input)
        
        print("→ Review Agent running...")
        review = review_agent(code)
        
        print("→ Testing Agent running...")
        tests = testing_agent(code)
        
        return f"CODE:\n{code}\n\nREVIEW:\n{review}\n\nTESTS:\n{tests}"
    
    # Productivity pipeline
    elif any(word in user_lower for word in ["task", "plan", "goal", "schedule", "organize"]):
        print("→ Task Manager Agent running...")
        tasks = task_manager_agent(user_input)
        return f"TASK PLAN:\n{tasks}"
    
    else:
        return "I'm not sure which agents to use. Try mentioning: research, write, code, or plan."