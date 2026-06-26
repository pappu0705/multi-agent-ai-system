# agents/base_agent.py
from dotenv import load_dotenv
load_dotenv()

import os
from google import genai

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def run_agent(name: str, system_prompt: str, user_message: str) -> str:
    """Universal agent runner — every agent uses this."""
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_message,
        config={"system_instruction": system_prompt}
    )
    return response.text